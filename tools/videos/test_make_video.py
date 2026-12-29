"""Checks that need neither the voice model nor a browser: python3 -m unittest discover tools/videos"""
import base64
import io
import json
import os
import tempfile
import unittest
import urllib.error
import wave
from pathlib import Path
from unittest import mock

import make_video as mv

HEADER = "---\ntitle: T\ncourse: C\n---\n\n# T\n\n"


def read(body):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "s.md"
        path.write_text(HEADER + body, encoding="utf-8")
        return mv.read_scenario(path)


class ScenarioTest(unittest.TestCase):
    def test_every_scenario_is_valid(self):
        paths = [path for path in mv.SCENARIOS.rglob("*.md") if path.name != "README.md"]
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path=path.name):
                mv.read_scenario(path)

    def test_items_follow_the_paragraph_above(self):
        _, [scene] = read("## A\n\nlayout: cards\n\n- fa-x | Zero\n\n> One\n> more.\n\n- 1969 | First\n\n> Two.\n\n- | Second | t\n")
        self.assertEqual(scene["narration"], ["One more.", "Two."])
        self.assertEqual([item["beat"] for item in scene["items"]], [-1, 0, 1])
        self.assertEqual(scene["items"][2]["tag"], "")

    def test_errors_give_the_line(self):
        for body, message in (("## A\nlayout: cards\nwhat\n", ":10: line not understood"),
                              ("## A\nlayout: nope\n> Hi.\n", "'layout:' must be"),
                              ("## A\nlayout: cards\n", "no narration"),
                              ("## A\n![x](missing.png)\n", "image not found")):
            with self.subTest(message=message), self.assertRaisesRegex(mv.ScenarioError, message):
                read(body)

    def test_page_escapes_and_times_items(self):
        header, [scene] = read("## A & B\n\nlayout: list\n\n> One.\n\n- x | a < **b**\n\n> Two.\n\n- fa-x | c\n")
        scene.update(beats=[0.7, 3.0], duration=5.0)
        page = mv.page(scene, header, 1, 1)
        self.assertIn("A &amp; B", page)
        self.assertIn("--at:0.700s;--until:3.000s", page)
        self.assertIn("--at:3.000s;--until:5.000s", page)
        self.assertIn("a &lt; <strong>b</strong>", page)


    def test_terminal_types_commands_then_shows_the_output(self):
        header, [scene] = read("## A\n\nlayout: terminal\n\n> One.\n\n```bash\n$ ls \\| wc\n  <3>\n```\n")
        scene.update(beats=[1.0], duration=5.0)
        (prompt, text, start, typing), (no_prompt, output, shown, _) = mv.terminal_lines(scene)
        self.assertEqual((prompt, start, no_prompt, output), ("$ ", 1.0, "", "  <3>"))
        self.assertGreater(shown, start + typing)
        self.assertIn("  &lt;3&gt;", mv.page(scene, header, 1, 1))

    def test_terminal_and_quiz_errors(self):
        for body, message in (("## A\nlayout: list\n> Hi.\n```\n$ ls\n```\n", "go together"),
                              ("## A\nlayout: terminal\n> Hi.\n```\n" + "x\n" * 15 + "```\n", "at most 14 lines"),
                              ("## A\nlayout: terminal\n> Hi.\n```\n$ ls\n", "not closed"),
                              ("## A\nlayout: quiz\n> Q?\n- [x] | True\n", "a quiz needs")):
            with self.subTest(message=message), self.assertRaisesRegex(mv.ScenarioError, message):
                read(body)

    def test_escaped_pipe_stays_in_an_item(self):
        _, [scene] = read("## A\n\nlayout: options\n\n> One.\n\n- a \\| b | Both\n")
        self.assertEqual((scene["items"][0]["tag"], scene["items"][0]["title"]), ("a | b", "Both"))


class TextTest(unittest.TestCase):
    def test_pronounce_replaces_whole_words(self):
        self.assertEqual(mv.pronounce("GNU GNUs", {"pronounce": "GNU = guh-noo"}), "guh-noo GNUs")

    def test_years_are_said_in_two_parts(self):
        self.assertEqual(mv.pronounce("In 1969, 2004 and 1900", {}), "In 19 69, 2004 and 1900")

    def test_sentences(self):
        self.assertEqual(mv.sentences("In 1.0 days. Then! 1969 came."), ["In 1.0 days.", "Then!", "1969 came."])

    def test_subtitles_cut_long_sentences_and_stay_in_order(self):
        scene = {"cues": [(0.5, 10.5, "word " * 40)], "duration": 11.0}
        blocks = mv.subtitles([scene, scene]).split("\n\n")
        self.assertEqual(len(blocks), 6)
        self.assertIn("00:00:00,500 -->", blocks[0])
        self.assertIn("--> 00:00:10,500", blocks[2])
        self.assertIn("00:00:11,500 -->", blocks[3])
        self.assertTrue(all(len(line) <= 60 for block in blocks for line in block.splitlines()))

    def test_no_chapter_under_ten_seconds(self):
        scenes = [{"options": {"chapter": name}, "duration": length} for name, length in (("A", 8.4), ("B", 20), ("C", 30))]
        self.assertIn("Chapters:\n0:00 A\n0:28 C\n\n", mv.description({"title": "T", "course": "C"}, scenes, "v"))


def wav(frames, rate=mv.RATE):
    sound = io.BytesIO()
    with wave.open(sound, "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(rate)
        file.writeframes(frames)
    return sound.getvalue()


class SpeechServiceTest(unittest.TestCase):
    SETTINGS = {"VOICE_API_URL": "https://speech.example/v1/", "VOICE_API_MODEL": "m", "VOICE_API_VOICE": "v",
                "VOICE_API_CREDIT": "", "MISTRAL_API_KEY": "secret"}

    def test_settings_come_from_the_files_then_the_environment(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(mv.voice_settings(Path(folder)), {})
            (Path(folder) / ".env").write_text("MISTRAL_API_KEY=k\n")
            self.assertEqual(mv.voice_settings(Path(folder)), {})
            (Path(folder) / ".voice.env").write_text("# note\nVOICE_API_URL=https://a\nVOICE_API_MODEL=m\n")
            with self.assertRaisesRegex(mv.ScenarioError, "not VOICE_API_VOICE$"):
                mv.voice_settings(Path(folder))
            os.environ["VOICE_API_VOICE"] = "v"
            settings = mv.voice_settings(Path(folder))
            self.assertEqual((settings["MISTRAL_API_KEY"], settings["VOICE_API_VOICE"]), ("k", "v"))

    def test_answer_is_a_wav_file_or_json(self):
        sound = wav(b"\1\2" * 10)
        self.assertEqual(mv.speech_frames(sound), b"\1\2" * 10)
        self.assertEqual(mv.speech_frames(json.dumps({"audio_data": base64.b64encode(sound).decode()}).encode()),
                         b"\1\2" * 10)
        for answer in (b"ID3", b"{}", wav(b"\0\0", 22050)):
            with self.assertRaises(mv.ScenarioError):
                mv.speech_frames(answer)

    def test_only_transient_errors_are_retried_and_the_key_is_not_shown(self):
        error = lambda code: urllib.error.HTTPError("u", code, "m", {}, io.BytesIO(b"why"))     # noqa: E731
        answer = mock.MagicMock()
        answer.__enter__.return_value.read.return_value = b"sound"
        voice = mv.ApiVoice(self.SETTINGS)
        with mock.patch("time.sleep"), mock.patch("urllib.request.urlopen") as urlopen:
            urlopen.side_effect = [error(503), TimeoutError("slow"), answer]
            self.assertEqual(voice.request("Hi."), b"sound")
            self.assertEqual(urlopen.call_args.args[0].full_url, "https://speech.example/v1/audio/speech")
            urlopen.side_effect = [error(401)]
            with self.assertRaisesRegex(mv.ScenarioError, "HTTP 401: why") as raised:
                voice.request("Hi.")
            self.assertNotIn("secret", str(raised.exception))

    def test_kokoro_spellings_are_adapted_to_the_service(self):
        said = mv.pronounce("In 1969, add -a to /etc/skel.", {"pronounce": "-a = eh, /etc/skel = et-see skell"})
        self.assertEqual(mv.service_text(said), "In 1969, add A to etsy skell.")
        self.assertEqual(mv.service_text("the capital capital eh key"), "the capital A key")

    def test_silence_around_the_voice_is_removed(self):
        voice, silence = b"\0\x20" * 2400, bytes(2 * mv.RATE)
        self.assertEqual(len(mv.trim(silence + voice + silence)), len(voice) + 2 * 2 * round(0.05 * mv.RATE))
        with self.assertRaisesRegex(mv.ScenarioError, "silent"):
            mv.trim(silence)

    def test_each_voice_has_its_own_cache(self):
        voice, other = mv.ApiVoice(self.SETTINGS), mv.ApiVoice({**self.SETTINGS, "VOICE_API_VOICE": "w"})
        self.assertNotEqual(voice.path("Hi."), other.path("Hi."))
        self.assertEqual(voice.path("Hi."), mv.ApiVoice(self.SETTINGS).path("Hi."))


if __name__ == "__main__":
    unittest.main()
