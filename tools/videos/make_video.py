"""Create a training video from a Markdown scenario (format: scenario/README.md).

Run it through build.sh, which installs what it needs. Steps:
1. read the scenario and speak each sentence of the narration (Kokoro, or a speech service);
2. turn each scene into an HTML page (theme.css) whose animations follow the narration;
3. film each page frame by frame (Chromium), several scenes at the same time;
4. join scenes and sound (FFmpeg), write the subtitles and the description.
"""
import argparse
import base64
import hashlib
import html
import inspect
import io
import json
import math
import os
import re
import shutil
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
import wave
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
SCENARIOS = REPO / "scenario"
BUILD = REPO / "build" / "videos"
CACHE = BUILD / "cache"
LOGO = REPO / "decks" / "assets" / "rocky_logo_white.png"

WIDTH, HEIGHT, FPS = 1920, 1080, 30
RATE = 24000                                    # sample rate of Kokoro
LEAD, SENTENCE_GAP, PARAGRAPH_GAP, TAIL = 0.7, 0.25, 0.55, 0.9     # silences, in seconds
LAYOUTS = {"cover", "section", "list", "cards", "stack", "timeline", "split", "quote", "screenshot", "terminal",
           "options", "quiz", "end"}
OPTIONS = {"layout", "kicker", "subtitle", "chapter"}
QUIZ_PAUSE = 4.0                                # time to think before the answer of a quiz, in seconds
TYPING, TYPING_MAX = 0.05, 1.8                  # seconds per character typed in a terminal, longest typing
TERMINAL_COLUMNS, TERMINAL_ROWS = 96, 14        # beyond this, the text would be too small to be read
PROMPT = re.compile(r"(?:\[[^\]]*\][#$]|[#$]|shell >) (?=\S)")
SUBTITLE_MAX = 84                               # characters, i.e. two lines
MAX_MINUTES = 15
API_JOBS, API_TRIES = 4, 5                      # requests sent to a speech service at the same time, tries of each one
MIN_CHAPTER = 10                                # seconds; YouTube ignores all the chapters if one is shorter


class ScenarioError(Exception):
    """The scenario cannot be used; the message says where and why."""


# ------------------------------------------------------------------ scenario
def read_scenario(path):
    """Return (header, scenes). A scene is {title, options, narration: [paragraph], items, figure}."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ScenarioError(f"{path}: the file must start with a header between two '---' lines")
    end = lines.index("---", 1)
    header = dict(re.split(r":\s*", line, maxsplit=1) for line in lines[1:end] if ":" in line)
    for key in ("title", "course"):
        if not header.get(key):
            raise ScenarioError(f"{path}: '{key}:' is missing in the header")

    scenes, quoted, fenced = [], False, False
    for number, line in enumerate(lines[end + 1:], end + 2):
        where = f"{path}:{number}"
        if scenes and line.startswith("```"):
            fenced, quoted = not fenced, False
            continue
        if fenced:
            scenes[-1]["code"].append((len(scenes[-1]["narration"]) - 1, line.rstrip()))
            continue
        line = line.strip()
        if line.startswith("## "):
            scenes.append({"title": line[3:].strip(), "options": {}, "narration": [], "items": [], "figure": None,
                           "code": [], "where": where})
        elif line and scenes:
            scene = scenes[-1]
            beat = len(scene["narration"]) - 1          # -1: visible before the narration
            option = re.match(r"(\w+):\s*(.+)", line)
            image = re.fullmatch(r"!\[(.*)\]\((.+)\)", line)
            if line.startswith(">"):
                text = line[1:].strip()
                if quoted and text:
                    scene["narration"][-1] += " " + text
                elif text:
                    scene["narration"].append(text)
                quoted = bool(text)
                continue
            if line.startswith("- "):
                fields = [field.strip().replace(r"\|", "|") for field in re.split(r"(?<!\\)\|", line[2:])]
                if len(fields) > 4:
                    raise ScenarioError(f"{where}: an item has at most 4 fields: tag | title | text | image")
                tag, title, text, picture = fields + [""] * (4 - len(fields))
                scene["items"].append({"tag": tag, "title": title, "text": text, "beat": beat,
                                       "image": picture and image_path(path, picture, where)})
            elif image:
                scene["figure"] = {"alt": image[1], "image": image_path(path, image[2], where), "beat": beat}
            elif option and option[1] in OPTIONS:
                scene["options"][option[1]] = option[2]
            elif not line.startswith("<!--"):
                raise ScenarioError(f"{where}: line not understood: {line}")
        quoted = False
    if not scenes:
        raise ScenarioError(f"{path}: no scene ('## Title')")
    if fenced:
        raise ScenarioError(f"{path}: a ``` block is not closed")
    for scene in scenes:
        check_layout(scene)
        if scene["options"].get("layout") not in LAYOUTS:
            raise ScenarioError(f"{scene['where']}: 'layout:' must be one of {', '.join(sorted(LAYOUTS))}")
        if not scene["narration"]:
            raise ScenarioError(f"{scene['where']}: this scene has no narration ('> text')")
    return header, scenes


def check_layout(scene):
    """Check what the terminal and quiz layouts need."""
    layout, rows = scene["options"].get("layout"), [text for _, text in scene["code"]]
    if bool(rows) != (layout == "terminal"):
        raise ScenarioError(f"{scene['where']}: ``` blocks and 'layout: terminal' go together")
    if len(rows) > TERMINAL_ROWS or max(map(len, rows), default=0) > TERMINAL_COLUMNS:
        raise ScenarioError(f"{scene['where']}: a terminal shows at most {TERMINAL_ROWS} lines of "
                            f"{TERMINAL_COLUMNS} characters")
    if layout == "quiz" and (len(scene["narration"]) < 2 or {item["tag"] for item in scene["items"]} - {"[x]", "[ ]"}):
        raise ScenarioError(f"{scene['where']}: a quiz needs '- [ ] | wrong' and '- [x] | right' items, "
                            "and a last paragraph of narration that gives the answer")


def image_path(scenario, relative, where):
    path = (scenario.parent / relative).resolve()
    if not path.is_file():
        raise ScenarioError(f"{where}: image not found: {relative}")
    return path


# ------------------------------------------------------------------ voice
def sentences(paragraph):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“])", paragraph)


def pronounce(text, header):
    """Replace the words of 'pronounce:' (word = how to say it, ...) in the text sent to the voice."""
    for pair in filter(None, header.get("pronounce", "").split(",")):
        word, _, said = pair.partition("=")
        text = re.sub(rf"(?<!\w){re.escape(word.strip())}(?!\w)", lambda _: said.strip(), text)
    # "19 69" is said "nineteen sixty-nine", "1969" would be "nineteen hundred sixty-nine".
    return re.sub(r"\b(1[1-9])([1-9]\d)\b", r"\1 \2", text)


class Voice:
    """sentence -> WAV file, kept in the cache."""

    def __init__(self, name, speed):
        self.name, self.speed, self.engine = name, speed, None

    def __call__(self, text):
        import numpy as np

        path = CACHE / f"{digest(self.name, self.speed, text)}.wav"
        if not path.exists():
            if self.engine is None:
                import onnxruntime
                from kokoro_onnx import Kokoro

                options = onnxruntime.SessionOptions()
                options.intra_op_num_threads = min(8, os.cpu_count() or 1)      # slower with more threads
                session = onnxruntime.InferenceSession(str(BUILD / "models/kokoro-v1.0.onnx"), options,
                                                       providers=["CPUExecutionProvider"])
                self.engine = Kokoro.from_session(session, str(BUILD / "models/voices-v1.0.bin"))
                if self.name not in self.engine.get_voices():
                    raise ScenarioError(f"unknown voice '{self.name}'. Available: "
                                        + ", ".join(self.engine.get_voices()))
            samples, rate = self.engine.create(text, voice=self.name, speed=self.speed,
                                               lang="en-gb" if self.name.startswith("b") else "en-us")
            assert rate == RATE
            write_wav(path, (np.clip(samples, -1, 1) * 32767).astype("<i2").tobytes())
        return path


# Spellings that 'pronounce:' uses for Kokoro and that the voices of a speech service say wrong -> what to send to them.
SERVICE_SPELLINGS = ((r"\bcapital(?: capital)? eh\b", "capital A"), (r"\bcapital capital\b", "capital"), (r"\beh\b", "A"),
                     (r"\bet-see\b", "etsy"), (r"\bswop\b", "swap"), (r"\bguh-nome\b", "GNOME"), (r"\bdell\b", "del"),
                     (r"\bext-(\d)", r"E-X-T \1"), (r"\bS-bin\b", "ess bin"), (r"\bprock\b", "proc"), (r"\bsiss\b", "sys"),
                     (r"\bS-S-H-D\b", "sshd"), (r"(?<!\S)/etc\b", "etsy"), (r"(?<!\S)/(?=\w)|(?<=\w)/(?=\w)", " "))
OPTION = re.compile(r"(?<!\S)-(?=[A-Za-z]+\b(?!-))([A-Za-z]+)")           # -l is said "dash L", -aG "dash A-G"


def service_text(text):
    for spelling, said in SERVICE_SPELLINGS:
        text = re.sub(spelling, said, text)
    text = OPTION.sub(lambda option: "dash " + "-".join(option[1].upper()), text)
    return re.sub(r"\b(1[1-9]) ([1-9]\d)\b", r"\1\2", text)              # these voices read years correctly


def voice_settings(folder=REPO):
    """Settings of the speech service: the environment, then .voice.env and .env (not in git); {} if there is none."""
    values = {}
    for name in (".env", ".voice.env"):
        if (folder / name).is_file():
            for line in (folder / name).read_text(encoding="utf-8").splitlines():
                key, equal, value = line.partition("=")
                if equal and not line.startswith("#"):
                    values[key.strip()] = value.strip()
    names = ("VOICE_API_URL", "VOICE_API_MODEL", "VOICE_API_VOICE", "VOICE_API_CREDIT", "MISTRAL_API_KEY")
    settings = {name: os.environ.get(name) or values.get(name, "") for name in names}
    if not settings["VOICE_API_URL"]:
        return {}
    missing = [name for name in names if not settings[name] and name != "VOICE_API_CREDIT"]
    if missing:
        raise ScenarioError(f"VOICE_API_URL is set, but not {', '.join(missing)}")
    return settings


class ApiVoice:
    """sentence -> WAV file, kept in the cache, spoken by a service with the speech API of OpenAI."""

    def __init__(self, settings):
        self.url, self.model = settings["VOICE_API_URL"].rstrip("/"), settings["VOICE_API_MODEL"]
        self.name, self.key = settings["VOICE_API_VOICE"], settings["MISTRAL_API_KEY"]
        self.credit = settings["VOICE_API_CREDIT"] or f"{self.model}, voice {self.name}"

    def path(self, text):
        text = service_text(text)
        return CACHE / f"{digest('speech-api', self.model, self.name, text)}.wav"

    def __call__(self, text):
        path = self.path(text)
        if not path.exists():
            write_wav(path, trim(speech_frames(self.request(service_text(text)))))
        return path

    def request(self, text):
        # Some private authorities lack an extension that Python 3.13 requires: only this check of form is lifted, the
        # certificate and the host name are still verified.
        context = ssl.create_default_context()
        context.verify_flags &= ~ssl.VERIFY_X509_STRICT
        body = {"model": self.model, "input": text, "voice": self.name, "response_format": "wav"}
        request = urllib.request.Request(self.url + "/audio/speech", json.dumps(body).encode(), {
            "Authorization": f"Bearer {self.key}", "Content-Type": "application/json"})
        for attempt in range(1, API_TRIES + 1):
            try:
                with urllib.request.urlopen(request, timeout=90, context=context) as answer:
                    return answer.read()
            except urllib.error.HTTPError as error:
                problem = f"HTTP {error.code}: {error.read()[:200].decode(errors='replace')}"
                if error.code != 429 and error.code < 500:
                    break
            except OSError as error:
                problem = str(error)
            if attempt < API_TRIES:
                time.sleep(2 ** attempt)
        raise ScenarioError(f"the speech service failed: {problem}")


def speech_frames(sound):
    """Samples of the answer of a speech service: a WAV file, or JSON that contains one in base64."""
    if sound[:1] == b"{":
        sound = base64.b64decode(json.loads(sound).get("audio_data", ""))
    if sound[:4] != b"RIFF":
        raise ScenarioError("the speech service did not return a WAV file")
    with wave.open(io.BytesIO(sound)) as wav:
        if (wav.getnchannels(), wav.getsampwidth(), wav.getframerate()) != (1, 2, RATE):
            raise ScenarioError(f"the speech service must return mono, 16-bit sound at {RATE} Hz")
        return wav.readframes(wav.getnframes())         # stops at the end of the data, even if the header announces more


def trim(frames, level=200, margin=0.05):
    """Remove the silence before and after the voice: the pauses are those of speak()."""
    import numpy as np

    loud = np.flatnonzero(np.abs(np.frombuffer(frames, "<i2").astype(int)) > level)
    if not len(loud):
        raise ScenarioError("the speech service returned a silent sound")
    keep = round(margin * RATE)
    return frames[2 * max(0, loud[0] - keep):2 * (loud[-1] + 1 + keep)]


def write_wav(path, frames):
    partial = path.with_suffix(".part")
    with wave.open(str(partial), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(RATE)
        wav.writeframes(frames)
    partial.replace(path)


def read_wav(path):
    with wave.open(str(path)) as wav:
        return wav.readframes(wav.getnframes())


def speak(scene, voice, header):
    """Add to the scene its sound, its cues [(start, end, sentence)], the start of each paragraph and its duration."""
    silence = lambda seconds: bytes(2 * round(seconds * RATE))          # noqa: E731
    seconds = lambda: len(sound) / 2 / RATE                             # noqa: E731
    sound, scene["cues"], scene["beats"] = bytearray(silence(LEAD)), [], []
    for i, paragraph in enumerate(scene["narration"]):
        answer = scene["options"]["layout"] == "quiz" and i == len(scene["narration"]) - 1
        sound += silence(QUIZ_PAUSE if answer else PARAGRAPH_GAP if i else 0)
        scene["beats"].append(seconds())
        for j, sentence in enumerate(sentences(paragraph)):
            sound += silence(SENTENCE_GAP if j else 0)
            start = seconds()
            sound += read_wav(voice(pronounce(sentence, header)))
            scene["cues"].append((start, seconds(), sentence))
    # A whole number of frames, so that sound and image never drift apart.
    typed = max((at + length for *_, at, length in terminal_lines(scene)), default=0)
    scene["frames"] = math.ceil(max(seconds() + TAIL, typed + 2) * FPS)
    scene["duration"] = scene["frames"] / FPS
    scene["sound"] = bytes(sound + bytes(2 * round(scene["duration"] * RATE) - len(sound)))


def terminal_lines(scene):
    """[(prompt, text, start, typing time)] of a terminal: a command is typed, then its output appears."""
    lines, clock = [], 0.0
    for beat, text in scene["code"]:
        clock = max(clock, scene["beats"][beat] if beat >= 0 else 0.3)
        prompt = PROMPT.match(text)
        prompt = prompt[0] if prompt else ""
        length = min(TYPING_MAX, TYPING * len(text[len(prompt):])) if prompt else 0
        if prompt and lines:
            clock += 0.4
        lines.append((prompt, text[len(prompt):], clock, length))
        clock += length + 0.35 if prompt else 0.05
    return lines


# ------------------------------------------------------------------ pages
def rich(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(text, quote=False))
    return re.sub(r"`(.+?)`", r"<code>\1</code>", text)


def terminal_html(scene):
    """The window of a terminal; its text is as large as its longest line and its number of lines allow."""
    lines = terminal_lines(scene)
    if not lines:
        return ""
    columns = max(len(prompt + text) for prompt, text, *_ in lines)
    body = "".join(
        f'<div class="line {"command" if prompt else "output"}" style="--at:{at:.3f}s;--type:{length:.3f}s;'
        f'--chars:{max(1, len(text))}"><span class="prompt">{html.escape(prompt)}</span>'
        f'<span class="typed">{html.escape(text)}</span></div>' for prompt, text, at, length in lines)
    return (f'<div class="terminal-window" style="--columns:{max(columns, 40)};--rows:{len(lines)}">'
            f'<div class="bar"><i></i><i></i><i></i></div><div class="code">{body}</div></div>')


def tag_html(tag):
    if tag in ("[x]", "[ ]"):
        return f'<span class="tag box {"right" if tag == "[x]" else "wrong"}"></span>'
    if re.match(r"fa-[\w-]", tag):
        family = "" if re.match(r"fa-(solid|regular|brands) ", tag) else "fa-solid "
        return f'<span class="tag icon"><i class="{family}{html.escape(tag)}"></i></span>'
    return f'<span class="tag">{rich(tag)}</span>' if tag else ""


def page(scene, header, position, total):
    """HTML page of a scene; the names used here are those of theme.css."""
    # Visible items and images enter one after the other from 0.3 s, the others with their paragraph.
    start = lambda beat: scene["beats"][beat] if beat >= 0 else 0.3     # noqa: E731
    options, duration = scene["options"], scene["duration"]

    items = []
    beats = sorted({item["beat"] for item in scene["items"]})
    for i, item in enumerate(scene["items"]):
        rank = sum(1 for other in scene["items"][:i] if other["beat"] == item["beat"])
        later = [beat for beat in beats if beat > item["beat"]]
        until = start(later[0]) if later else duration
        text = f"<p>{rich(item['text'])}</p>" if item["text"] else ""
        picture = f'<img class="picture" src="{item["image"].as_uri()}" alt="">' if item["image"] else ""
        items.append(f'<li class="item" style="--i:{i};--at:{start(item["beat"]) + 0.15 * rank:.3f}s;--until:{until:.3f}s">'
                     f'{tag_html(item["tag"])}<div class="body"><h2>{rich(item["title"])}</h2>{text}</div>{picture}</li>')
    figure = scene["figure"]
    figure = (f'<figure class="figure" style="--at:{start(figure["beat"]):.3f}s">'
              f'<img src="{figure["image"].as_uri()}" alt="{html.escape(figure["alt"])}"></figure>') if figure else ""
    line = lambda name: f'<p class="{name}">{rich(options[name])}</p>' if name in options else ""   # noqa: E731
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{html.escape(scene["title"])}</title>
<link rel="stylesheet" href="{(HERE / "theme.css").as_uri()}"></head>
<body style="--dur:{duration:.3f}s">
<div class="backdrop"></div>
<main class="scene {options["layout"]}" \
style="--n:{len(items)};--answer:{scene["beats"][-1]:.3f}s;--think:{QUIZ_PAUSE}s">
<header class="head">{line("kicker")}<h1>{rich(scene["title"])}</h1>{line("subtitle")}</header>
{figure}{terminal_html(scene)}
{'<ol class="items">' + "".join(items) + "</ol>" if items else ""}
</main>
<footer class="brand"><img src="{LOGO.as_uri()}" alt="Rocky Linux">\
<span class="course">{html.escape(header["course"])}</span><span class="count">{position} / {total}</span></footer>
</body></html>
"""


# ------------------------------------------------------------------ film
def browser_path():
    for name in ("chromium-browser", "google-chrome"):
        if shutil.which(name):
            return shutil.which(name)
    raise ScenarioError("Chromium is missing: run tools/videos/build.sh")


def ffmpeg(*arguments):
    import imageio_ffmpeg

    return [imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-y", *map(str, arguments)]


def film(source, target, frames):
    """Film an HTML page: each animation is moved to the time of each frame, so that nothing depends on the speed
    of the computer."""
    from playwright.sync_api import sync_playwright

    partial = target.with_suffix(".part.mp4")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=browser_path())
        tab = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT})
        tab.goto(source.as_uri())
        broken = tab.evaluate("""async () => {
            document.getAnimations().forEach(a => a.pause());
            await document.fonts.ready;
            return [...document.images].filter(i => !i.naturalWidth).map(i => i.src);
        }""")
        if broken:
            raise ScenarioError(f"images that cannot be displayed: {', '.join(broken)}")
        encoder = subprocess.Popen(
            # Few threads and a short lookahead: with one thread per core, each encoder would take 1 GB of memory.
            ffmpeg("-threads", 1, "-f", "image2pipe", "-framerate", FPS, "-c:v", "mjpeg", "-i", "-",
                   "-c:v", "libx264", "-crf", 18, "-preset", "medium", "-threads", 2, "-rc-lookahead", 20,
                   "-filter_threads", 1, "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                   "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", partial),
            stdin=subprocess.PIPE)
        for frame in range(frames):
            tab.evaluate("ms => document.getAnimations().forEach(a => { a.currentTime = ms; })", frame * 1000 / FPS)
            encoder.stdin.write(tab.screenshot(type="jpeg", quality=95))
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError(f"FFmpeg failed on {source}")
        browser.close()
    partial.replace(target)


def digest(*parts):
    data = hashlib.sha256()
    for part in parts:
        data.update(part if isinstance(part, bytes) else str(part).encode())
        data.update(b"\0")
    return data.hexdigest()[:20]


def default_jobs():
    """Scenes filmed at the same time: each one takes about 1 GB, use at most half of the available memory."""
    available = int(re.search(r"MemAvailable:\s+(\d+)", Path("/proc/meminfo").read_text())[1]) / 1024 ** 2
    return max(1, min(4, (os.cpu_count() or 1) // 3, int(available / 2)))


def film_all(scenes, header, numbers, workers):
    """Film the scenes that are not in the cache; return the path of the clip of each scene."""
    common = [(HERE / "theme.css").read_bytes(), inspect.getsource(film), LOGO.read_bytes()]
    jobs, clips = {}, []
    for number in numbers:
        scene = scenes[number - 1]
        content = page(scene, header, number, len(scenes))
        images = [part["image"].read_bytes() for part in [*scene["items"], scene["figure"]] if part and part["image"]]
        clip = CACHE / f"{digest(content, *common, *images)}.mp4"
        clips.append(clip)
        if not clip.exists():
            source = clip.with_suffix(".html")
            source.write_text(content, encoding="utf-8")
            jobs[clip] = (number, source, scene["frames"])
    # Longest scenes first: the pool finishes sooner. Each worker runs a browser and an encoder.
    order = sorted(jobs.items(), key=lambda job: -job[1][2])
    with ProcessPoolExecutor(workers) as pool:
        futures = [(number, pool.submit(film, source, clip, frames)) for clip, (number, source, frames) in order]
        for done, (number, future) in enumerate(futures, 1):
            future.result()
            print(f"    scene {number} filmed ({done}/{len(futures)})", flush=True)
    return clips


# ------------------------------------------------------------------ outputs
def clock(seconds, separator=","):
    ms = round(seconds * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02}{separator}{ms % 1000:03}"


def subtitles(scenes):
    """SubRip text; a long sentence is cut in blocks of two lines, timed in proportion to their length."""
    blocks, offset = [], 0.0
    for scene in scenes:
        for start, end, sentence in scene["cues"]:
            parts = [""]
            for word in sentence.split():
                if parts[-1] and len(parts[-1]) + 1 + len(word) > SUBTITLE_MAX:
                    parts.append("")
                parts[-1] = f"{parts[-1]} {word}".strip()
            position = offset + start
            for part in parts:
                length = (end - start) * len(part) / sum(map(len, parts))
                blocks.append(f"{len(blocks) + 1}\n{clock(position)} --> {clock(position + length)}\n{two_lines(part)}\n")
                position += length
        offset += scene["duration"]
    return "\n".join(blocks)


def two_lines(text):
    if len(text) <= SUBTITLE_MAX // 2:
        return text
    middle = min((i for i, char in enumerate(text) if char == " "), key=lambda i: abs(i - len(text) / 2))
    return f"{text[:middle]}\n{text[middle + 1:]}"


def description(header, scenes, voice):
    chapters, offset, last = [], 0.0, -MIN_CHAPTER
    for scene in scenes:
        if "chapter" in scene["options"] and int(offset) - last >= MIN_CHAPTER:
            last = int(offset)
            chapters.append(f"{int(offset) // 60}:{int(offset) % 60:02} {scene['options']['chapter']}")
        offset += scene["duration"]
    return "\n".join([header["title"], header["course"], "", "Chapters:", *chapters, "",
                      f"The narration is spoken by a synthetic voice: {voice}.",
                      "Made with the Rocky Linux Academy: https://github.com/rocky-linux/academy", ""])


def assemble(clips, scenes, target):
    playlist, sound = CACHE / f"{target.stem}.txt", CACHE / f"{target.stem}.wav"
    playlist.write_text("".join(f"file '{clip.name}'\n" for clip in clips))
    write_wav(sound, b"".join(scene["sound"] for scene in scenes))
    partial = target.with_suffix(".part.mp4")
    subprocess.run(ffmpeg("-f", "concat", "-i", playlist, "-i", sound, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                          "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", 48000,
                          "-movflags", "+faststart", partial), check=True)
    partial.replace(target)


def main():
    parser = argparse.ArgumentParser(description="Create a training video from a Markdown scenario.")
    parser.add_argument("scenario", type=Path)
    parser.add_argument("--scene", type=int, help="build only this scene (1 is the first)")
    parser.add_argument("--voice", help="voice to use instead of the one of the scenario")
    parser.add_argument("--jobs", type=int, default=default_jobs(),
                        help="scenes filmed at the same time, about 1 GB of memory each (here: %(default)s)")
    arguments = parser.parse_args()
    if arguments.jobs < 1:
        parser.error("--jobs must be at least 1")
    path = arguments.scenario.resolve()
    if not path.is_file() or not path.is_relative_to(SCENARIOS):
        raise ScenarioError(f"{arguments.scenario}: not a file of {SCENARIOS}")

    header, scenes = read_scenario(path)
    numbers = [arguments.scene] if arguments.scene is not None else list(range(1, len(scenes) + 1))
    if not 1 <= numbers[0] <= len(scenes):
        raise ScenarioError(f"--scene must be between 1 and {len(scenes)}")
    chosen = [scenes[number - 1] for number in numbers]
    CACHE.mkdir(parents=True, exist_ok=True)

    print(f"==> Voice: {len(chosen)} scene(s)", flush=True)
    settings = {} if arguments.voice else voice_settings()
    if settings:
        voice = ApiVoice(settings)
        credit = voice.credit
        texts = {pronounce(sentence, header) for scene in chosen for paragraph in scene["narration"]
                 for sentence in sentences(paragraph)}
        with ThreadPoolExecutor(API_JOBS) as pool:
            list(pool.map(voice, texts))                # fills the cache
    else:
        name = arguments.voice or header.get("voice", "af_heart")
        voice, credit = Voice(name, float(header.get("speed", 1))), f"Kokoro-82M, voice {name} (Apache 2.0)"
    for scene in chosen:
        speak(scene, voice, header)
    del voice                                       # frees the memory of the voice model
    total = sum(scene["duration"] for scene in chosen)
    if total > MAX_MINUTES * 60:
        raise ScenarioError(f"{path.name}: {total / 60:.1f} minutes of video, the limit is {MAX_MINUTES}: split the scenario in two")
    print(f"==> Images: {total / 60:.1f} minutes of video", flush=True)
    clips = film_all(scenes, header, numbers, arguments.jobs)

    suffix = f"-scene{arguments.scene}" if arguments.scene is not None else ""
    target = BUILD / path.relative_to(SCENARIOS).with_name(f"{path.stem}{suffix}.mp4")
    target.parent.mkdir(parents=True, exist_ok=True)
    assemble(clips, chosen, target)
    target.with_suffix(".srt").write_text(subtitles(chosen), encoding="utf-8")
    if not suffix:
        target.with_suffix(".txt").write_text(description(header, scenes, credit), encoding="utf-8")
    print(f"==> Done: {target.relative_to(REPO)} ({int(total) // 60}:{int(total) % 60:02})")


if __name__ == "__main__":
    try:
        main()
    except ScenarioError as error:
        sys.exit(f"Error: {error}")
