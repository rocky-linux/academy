# Video scenarios

A scenario is a Markdown file that drives the automatic creation of a training video, with a synthetic English voice.
This folder mirrors `decks/`: `scenario/admin_guide/01-presentation-1-history.md` is the first part of the video version of
`decks/admin_guide/01-presentation.md`.

Decks are written to be *read* with a trainer in the room; a video needs a narration and lighter screens.
That is why the scenario is a separate file, which reuses the screenshots and diagrams of the deck.

## Create a video

```bash
./tools/videos/build.sh scenario/admin_guide/01-presentation-1-history.md
```

The first run installs what is missing (see below). The result is in `build/videos/admin_guide/`:

| File | Content |
|---|---|
| `01-presentation-1-history.mp4` | the video, 1920 × 1080, 30 frames per second, H.264 and AAC |
| `01-presentation-1-history.srt` | the subtitles |
| `01-presentation-1-history.txt` | the description, with timed chapters and credits, ready for a video platform |

| Option | Role |
|---|---|
| `--scene 4` | build only scene 4 (`01-presentation-1-history-scene4.mp4`), to check a change quickly |
| `--voice am_michael` | use this Kokoro voice instead of the one of the scenario, or of the speech service (see below) |
| `--jobs 2` | number of scenes filmed at the same time, about 1 GB of memory each; by default 1 to 4, according to the free memory |

Voices and scenes are cached in `build/videos/cache/`: after a change, only the modified scenes are built again.

## Use a speech service

By default, the voice is Kokoro, on your computer. A service with the speech API of OpenAI (`/audio/speech`) can be used
instead. Write its settings in a `.voice.env` file at the root of the repository, which Git ignores:

```bash
VOICE_API_URL=https://speech.example.com/v1
VOICE_API_MODEL=model-name
VOICE_API_VOICE=voice-name
VOICE_API_CREDIT=Name of the model and of the voice, for the description
```

The key is `MISTRAL_API_KEY`, in `.env` (ignored by Git too). Environment variables take precedence over both files.

* The service must return mono, 16-bit WAV sound at 24 kHz. The narration is sent to it, sentence by sentence.
* The `voice:` and `speed:` of the scenario are then ignored. `--voice` goes back to Kokoro for one video.

## Upload to YouTube

```bash
./tools/videos/upload.sh --dry-run    # show what would be sent, without connecting
./tools/videos/upload.sh --playlist "Rocky Linux Admin Guide"    # send all the videos that are not on YouTube yet, as private
./tools/videos/upload.sh build/videos/admin_guide/00-toc.mp4 --privacy unlisted
```

Before the first upload, in the [Google Cloud console](https://console.cloud.google.com/): enable *YouTube Data API v3*, create an
OAuth client of type *Desktop app* and save its file as `~/.config/script-video/client_secret.json`. The first run opens
the browser to choose the channel. The script shows its name and asks for a confirmation before sending anything.

* Each video gets its title, description with chapters, English subtitles, and the *Education* category. It is declared in
  English, not made for kids, without altered content or paid promotion.
* `--playlist` adds the videos to the playlist with exactly this title, in the order of their names. If it does not exist, it is
  created with the visibility given by `--privacy`. Videos sent earlier without a playlist are added too, without a new upload.
* The API cannot change the age restriction: a new video has none, unless the channel has another default setting.
* `~/.config/script-video/uploads.json` lists the videos already sent, they are skipped. YouTube cannot replace a video: to send
  a new version, delete the old one on YouTube, remove its entry from this file and run the script again.
* While the Google application is in *Testing* mode, the login expires after 7 days: the browser opens again.

## What gets installed

* RPM packages, with `sudo dnf`, only if they are missing: `python3.12` and `chromium` (from EPEL on Rocky Linux).
* A Python environment in `build/videos/venv/`: [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) (voice),
  [Playwright](https://playwright.dev/python/) (drives Chromium) and a static build of FFmpeg.
* About 350 MB of downloads in `build/videos/models/`: the voice model (Apache 2.0) and the Red Hat Display font (OFL).

Creating a video then runs entirely on your computer: no account, no cloud service, no GPU, unless you choose a speech service.
To start from scratch, delete `build/videos/`.

## Format of a scenario

```markdown
---
title: Introduction to Linux
course: Rocky Linux Academy · Admin Guide
voice: af_heart
speed: 1.0
pronounce: GNU = gnu, sudo = soo-doo
---

# Introduction to Linux

## The jobs of the system

layout: cards
kicker: What is an operating system?

> The operating system has several jobs.

> First, it manages the memory.

- fa-memory | Memory | Physical and virtual

> It also protects your files.

- fa-lock | Files | No unauthorized access
```

* `## Title` starts a scene. Everything before the first scene, except the header, is ignored.
* `> text` is **narration**. The text is spoken, and is the source of the subtitles.
* `- tag | title | text | image` is an **item** shown on the screen. It appears when the narration paragraph *above it*
  starts. Items placed before any narration are visible from the beginning. The last fields can be omitted, and an empty
  field is allowed. The tag is a [Font Awesome 6](https://fontawesome.com/search?o=r&m=free) icon (`fa-memory`,
  or `fa-brands fa-linux` for a brand), a year or a short text.
* `![description](path)` is the main image of the scene: a screenshot or a diagram, never a decoration. It follows the same
  timing rule. Paths are relative to the scenario.
* `**bold**` highlights words on the screen.
* `layout:`, `kicker:` (small line above the title) and `subtitle:` are the options of a scene.
* `chapter: Name` on a scene starts a chapter in the description.

| Layout | Use |
|---|---|
| `cover` | opening: title, subtitle and logo |
| `section` | title of a new part |
| `list` | 2 to 6 short lines, such as the objectives |
| `cards` | 2 to 6 cards with an icon, a title and a text |
| `stack` | layers piled from top to bottom (user, applications, system, hardware) |
| `timeline` | 2 to 4 dated events, the current one is highlighted |
| `split` | one diagram or screenshot, required, and 1 to 4 items beside it |
| `quote` | a key sentence in large type (the title), with optional items |
| `screenshot` | a very large image under the title, without items |
| `terminal` | a terminal: commands typed on the screen and their output, with 0 to 4 items that explain them |
| `options` | a table of 2 to 8 options, keys or formats (the tag) and their meaning |
| `quiz` | a question (the title), 2 to 6 answers, time to think, then the right answers |
| `end` | closing: title, subtitle and logo |

### Terminals

````markdown
## List the files

layout: terminal

> The l option gives the details of each file.

```bash
$ ls -l /etc/hosts
-rw-r--r--. 1 root root 158 Jun 23 2020 /etc/hosts
```

- -l | Long format
````

A line that starts with a prompt (`$ `, `# `, `[root]# `, `shell > `) is typed, the others appear as output. A block starts
with the narration paragraph above it, like items; several blocks of a scene fill the same terminal.
At most 14 lines of 96 characters per scene (60 with items beside the terminal).

### Quizzes

```markdown
## Is free software necessarily open source?

layout: quiz

> Is free software necessarily open source?

- [x] | True

- [ ] | False

> True. The source code of a free software is always available.
```

The last paragraph gives the answer: it comes after 4 seconds of silence, and lights up the `[x]` items.

### In every layout

`` `code` `` shows a command in a fixed-width font. Write `\|` to show a pipe in an item. Never use either in a narration.

## Writing tips

* A video lasts 15 minutes at most, the script refuses a longer one. Split the chapter in two scenarios, `NN-name-1-topic.md` and
  `NN-name-2-topic.md`, between two topics, with an `end` scene in the first and a `cover` scene in the second.
* Stay close to the deck: same order, same points, same vocabulary. Only correct what is proven wrong, with the smallest
  change, and add nothing the deck does not say.
* Write for the ear: short sentences, one idea each. Do not read the screen word for word.
* Keep the screens light: a few words per item.
* No decorative illustration: no clip art, no large logo. An image must carry information (a screenshot, a diagram). The icons
  of the items are enough to illustrate; a small real logo is fine as the 4th field of an item, to identify a product.
* Fix a bad pronunciation with `pronounce:` in the header, never by misspelling the narration: the subtitles use it too.
