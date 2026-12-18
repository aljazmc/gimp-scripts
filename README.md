# gimp-scripts

[![license: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![GIMP: 3 (tested 3.0.4 · 3.2.2)](https://img.shields.io/badge/GIMP-3%20%28tested%203.0.4%20%C2%B7%203.2.2%29-5c5543?logo=gimp&logoColor=white)](#requirements)
[![GIMP 2: not supported](https://img.shields.io/badge/GIMP%202-not%20supported-b60205?logo=gimp&logoColor=white)](#requirements)
[![Python: GIMP 3 API via GObject (gi)](https://img.shields.io/badge/Python-GIMP%203%20API%20via%20GObject%20%28gi%29-3776ab?logo=python&logoColor=white)](docs/gimp3-python.md)
[![API notes: docs/gimp3-python.md](https://img.shields.io/badge/API%20notes-docs%2Fgimp3--python.md-555555)](docs/gimp3-python.md)
[![headless: gimp-console, batch](https://img.shields.io/badge/headless-gimp--console%2C%20batch-555555)](#how-it-works)
[![formats: PNG · PSD · XCF · ICO · AVIF · JXL · TXT](https://img.shields.io/badge/formats-PNG%20%C2%B7%20PSD%20%C2%B7%20XCF%20%C2%B7%20ICO%20%C2%B7%20AVIF%20%C2%B7%20JXL%20%C2%B7%20TXT-0a7bbb)](#formats)
[![AVIF/HEIF: need libheif encoder plugins](https://img.shields.io/badge/AVIF%2FHEIF-need%20libheif%20encoder%20plugins-d97706)](#requirements)
[![Docker: aljazmc/gimp-debian:3.0.4](https://img.shields.io/badge/Docker-aljazmc%2Fgimp--debian%3A3.0.4-2496ed?logo=docker&logoColor=white)](https://hub.docker.com/r/aljazmc/gimp-debian)
[![run: ./project.sh <project> <format>](https://img.shields.io/badge/run-.%2Fproject.sh%20%3Cproject%3E%20%3Cformat%3E-333333?logo=gnubash&logoColor=white)](#usage)
[![platform: GNU/Linux](https://img.shields.io/badge/platform-GNU%2FLinux-fcc624?logo=linux&logoColor=white)](#requirements)
[![lint: Ruff · ShellCheck](https://img.shields.io/badge/lint-Ruff%20%C2%B7%20ShellCheck-4b5563)](CONTRIBUTING.md)
[![Conventional Commits: 1.0.0](https://img.shields.io/badge/Conventional%20Commits-1.0.0-fe5196?logo=conventionalcommits&logoColor=white)](CONTRIBUTING.md#commits)
[![Last commit](https://img.shields.io/github/last-commit/aljazmc/gimp-scripts?logo=github&logoColor=white)](https://github.com/aljazmc/gimp-scripts/commits/main)

**Raster images, painted as code.** Python paints with layers, paths,
gradients and filters in GIMP 3, without opening a window, and one command
exports the picture to any of 50 formats, from PNG and Photoshop to icons,
brushes and ASCII art.

![A neon butterfly over a synthwave grid and a striped sun](gallery/cyberpunk-butterfly00.png)

The same image in two of the less usual formats:

| ASCII art, `txt` | Icon, `ico` |
| --- | --- |
| ![The butterfly as 80×45 characters](gallery/cyberpunk-butterfly00-txt.png) | ![The butterfly as a 256×256 icon](gallery/cyberpunk-butterfly00-ico.png) |

## Quick start

```sh
git clone https://github.com/aljazmc/gimp-scripts.git
cd gimp-scripts
./project.sh cyberpunk-butterfly00 png
```

The image is now in `build/cyberpunk-butterfly00.png`.

## Requirements

You need **GIMP 3**, and nothing else: it brings its own Python support. GIMP 2
has a different API and doesn't work. The scripts are tested with GIMP 3.0.4
(Debian 13) and 3.2.2 (Ubuntu 26.04).

- `project.sh` looks for `gimp-console-3.0`. Name another one in `GIMP`, such as
  `GIMP=gimp-console-3.2 ./project.sh …`.
- On Debian and Ubuntu, `avif` also needs `libheif-plugin-aomenc`, and `heif`
  needs `libheif-plugin-x265`.

**Or only Docker.** The image
[aljazmc/gimp-debian](https://hub.docker.com/r/aljazmc/gimp-debian) has GIMP 3.0
and every encoder:

```sh
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/repo" -w /repo \
    aljazmc/gimp-debian:3.0.4 ./project.sh cyberpunk-butterfly00 png
```

## Usage

| Command | What it does |
| --- | --- |
| `./project.sh <project> <format>` | builds one format |
| `./project.sh <project> all` | builds every format, in three to four minutes |
| `./project.sh all <format>` | builds every project |
| `./project.sh <project> [<format>] clean` | removes the outputs of a project, or one of them |
| `./project.sh clean [-n]` | removes `build/`, `xcf/`, the caches and Python's bytecode; `-n` lists them only |

`clean` without a project removes only what git ignores and does not track, so
never a committed file or a secret, works from whichever directory it is run,
and prints nothing unless something fails. Your scripts in `scripts/` that git
ignores stay.

> [!IMPORTANT]
> Existing outputs are skipped. After you change a script, clean its output
> before you build it again.

### Formats

| Kind | Formats | What you get |
| --- | --- | --- |
| Images | `png` `jpg` `webp` `avif` `heif` `jxl` `qoi` `gif` `bmp` `tif` `tga` `pcx` `ras` `sgi` `xwd` `pix` `ff` `dds` `exr` `hdr` `pfm` `fits` `dcm` `cel` `data` | the whole image, flattened |
| Bitmaps | `pbm` `pgm` `ppm` `pnm` `pam` `xbm` `xpm` | the whole image, flattened |
| Print | `pdf` `ps` `eps` | one page |
| Layered | `xcf` `psd` `ora` | every layer, to keep editing; `xcf` goes to `xcf/` |
| Icons, cursors, brushes, patterns | `ico` `icns` `cur` `ani` `xmc` `gbr` `gih` `pat` | a centred square of 256×256, `icns` of 1024×1024 |
| Scaled down | `fli` `h` `html` `txt` | an animation, a C header, coloured characters and ASCII art |

## How it works

```
project.sh ──> scripts/export<format>.py ──> scripts/<project>/<name>.py
               exports through GIMP's PDB    load_project() paints the image
```

`project.sh` pipes the exporter of the format into GIMP's Python interpreter,
without a window and never into a GIMP you have open. The exporter runs the
project's script, which returns the layered image, and saves it with the options
of that format. Every script stands on its own and imports nothing from another
one.

- To script GIMP yourself, read
  [Scripting GIMP 3 in Python, without a window](docs/gimp3-python.md).
- To paint an image of your own, see
  [Adding a project](CONTRIBUTING.md#adding-a-project).

The same butterfly, with the same coordinates, is also a vector drawing in
[inkscape-scripts](https://github.com/aljazmc/inkscape-scripts) and an animated
3D scene in [blender-scripts](https://github.com/aljazmc/blender-scripts).

## Troubleshooting

GIMP prints warnings such as `g_object_unref: assertion … failed` in successful
runs too. **Only a line that starts with `FAILED:` is a failure**, and the exit
code is then 1.

| What you see | What to do |
| --- | --- |
| `gimp-console-3.0 is required but was not found` | Install GIMP 3, or name its console in `GIMP`. |
| `Skipping build/… (already exists)` | Clean the output first: `./project.sh <project> <format> clean`. |
| `'NoneType' object has no attribute 'create_config'` | GIMP lacks the encoder of `avif` or `heif`, see [Requirements](#requirements). |
| `project not found: …/scripts/nature-fern` | The script must be named after the last part of its folder: `fern.py`. |
| The usage, instead of a build | The project or the format is misspelled. Give the whole name, `cyberpunk-butterfly00`. |

## License

The scripts and the files in `gallery/` are under the [MIT License](LICENSE).
[GIMP](https://www.gimp.org/about/COPYING) (GNU GPL, its `libgimp` under the
LGPL) and [GEGL](https://gegl.org/) (GNU LGPL) are not part of this repository.
What you make with GIMP is yours.
