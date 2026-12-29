# Rocky Linux Academy

## Purpose of the project

The Rocky Linux Academy project aims to enrich the methods of using documentation on Rocky Linux by adding the possibility of using presentations for possible courses on the subject.

## Software used

The project uses [Marp](https://marp.app/) (Markdown Presentation Ecosystem), the software is written in Javascript language and released under the MIT license.

The use of this ecosystem makes it possible to create the desired presentations from documents written in Markdown language, the Markdown document through the use of *tags* standardized by **Marp** can be quickly adapted to the specific needs of the presentation (the most common case is the division of a particularly long document into several slides).

### Installation of Marp

NOTE: Installation is not necessary for users of *VS Code* since *Marp* is provided as an extension for this editor.

Installation of the Marp ecosystem provides a set of transformation, document correctness and preview tools that allow full control of presentation creation. All these tools are provided by [Marp CLI](https://github.com/marp-team/marp-cli).

### Previewing the decks

With *VS Code*, open a deck and its Marp preview. To build the whole site as GitHub Pages does, then open `build/decks/index.html`:

```bash
mkdir -p build/decks && cp -R decks/* build/decks/
podman run --rm --security-opt label=disable -e MARP_USER=root:root -v "$PWD:/home/marp/app" docker.io/marpteam/marp-cli:v3.4.0 -I decks/ -o build/decks/ --html
```

## Training videos

The decks can also become training videos, created automatically with a synthetic voice.
Each video is driven by a Markdown scenario, see [scenario/README.md](scenario/README.md):

```bash
./tools/videos/build.sh scenario/admin_guide/01-presentation-1-history.md
```

To send the videos to YouTube, see [Upload to YouTube](scenario/README.md#upload-to-youtube).
