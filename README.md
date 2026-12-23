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
gradients and filters in GIMP 3, without opening a window, and a single command
exports the image to any of 50 formats, from PNG and Photoshop to icons, brushes
and ASCII art.

![A neon butterfly over a synthwave grid and a striped sun](gallery/cyberpunk-butterfly00.png)

The same image in two less common formats:

| ASCII art, `txt` | Icon, `ico` |
| --- | --- |
| ![The butterfly as 80×45 characters](gallery/cyberpunk-butterfly00-txt.png) | ![The butterfly as a 256×256 icon](gallery/cyberpunk-butterfly00-ico.png) |

## Quick start

```sh
git clone https://github.com/aljazmc/gimp-scripts.git
cd gimp-scripts
./project.sh cyberpunk-butterfly00 png
```

The image is written to `build/cyberpunk-butterfly00.png`.

## Requirements

The only requirement is **GIMP 3**, which includes its own Python support. GIMP 2
has a different API and is not supported. The scripts are tested with GIMP 3.0.4
(Debian 13) and 3.2.2 (Ubuntu 26.04).

- `project.sh` uses `gimp-console-3.0` by default. To use another binary, set
  `GIMP`, for example `GIMP=gimp-console-3.2 ./project.sh …`.
- On Debian and Ubuntu, `avif` also needs `libheif-plugin-aomenc`, and `heif`
  needs `libheif-plugin-x265`.

**Alternatively, Docker alone.** The image
[aljazmc/gimp-debian](https://hub.docker.com/r/aljazmc/gimp-debian) contains
GIMP 3.0 and every encoder:

```sh
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/repo" -w /repo \
    aljazmc/gimp-debian:3.0.4 ./project.sh cyberpunk-butterfly00 png
```

## Usage

| Command | Description |
| --- | --- |
| `./project.sh <project> <format>` | Builds one format of a project. |
| `./project.sh <project> all` | Builds every format of a project, in three to four minutes. |
| `./project.sh all <format>` | Builds one format of every project. |
| `./project.sh <project> [<format>] clean` | Removes all outputs of a project, or only the given format. |
| `./project.sh <project> test` | Tests a project: the universal tests and its own tests. `all` tests every project. |
| `./project.sh clean [-n]` | Removes `build/`, `xcf/`, the caches and Python's bytecode; `-n` only lists them. |

Without a project, `clean` removes only files that git ignores and does not
track, so it never touches a committed file or a secret. It works from any
directory and prints nothing unless something fails. Your own scripts in
`scripts/` that git ignores are kept.

> [!IMPORTANT]
> Existing outputs are skipped. After changing a script, clean its output before
> building it again.

### Formats

| Kind | Formats | Output |
| --- | --- | --- |
| Images | `png` `jpg` `webp` `avif` `heif` `jxl` `qoi` `gif` `bmp` `tif` `tga` `pcx` `ras` `sgi` `xwd` `pix` `ff` `dds` `exr` `hdr` `pfm` `fits` `dcm` `cel` `data` | the whole image, flattened |
| Bitmaps | `pbm` `pgm` `ppm` `pnm` `pam` `xbm` `xpm` | the whole image, flattened |
| Print | `pdf` `ps` `eps` | one page |
| Layered | `xcf` `psd` `ora` | every layer, for further editing; `xcf` is saved in `xcf/` |
| Icons, cursors, brushes, patterns | `ico` `icns` `cur` `ani` `xmc` `gbr` `gih` `pat` | a centred 256×256 square; `icns` is 1024×1024 |
| Scaled down | `fli` `h` `html` `txt` | an animation, a C header, coloured HTML characters and ASCII art |

## Tests

`scripts/test.py` builds a project, its layers kept, in GIMP without a window,
and runs two levels of tests on it: the universal tests of `tests/`, which
every project passes, and the project's own tests of
`scripts/<project>/tests/`. A test is a function `test_<what>(image,
project_dir)` in a file `test_<what>.py`. `tests/` is not a project.

```sh
./project.sh cyberpunk-butterfly00 test
./project.sh all test
```

## How it works

```
project.sh ──> scripts/export<format>.py ──> scripts/<project>/<name>.py
               exports through GIMP's PDB    load_project() paints the image
```

`project.sh` pipes the exporter for the requested format into GIMP's Python
interpreter, without a window and never into a running GIMP session. The
exporter runs the project's script, which returns the layered image, and saves
it with the options of that format. Every script is self-contained and imports
nothing from another script.

- To script GIMP yourself, read
  [Scripting GIMP 3 in Python, without a window](docs/gimp3-python.md).
- To create an image of your own, see
  [Adding a project](CONTRIBUTING.md#adding-a-project).

The same butterfly, with identical coordinates, also exists as a vector drawing in
[inkscape-scripts](https://github.com/aljazmc/inkscape-scripts) and an animated
3D scene in [blender-scripts](https://github.com/aljazmc/blender-scripts).

## Troubleshooting

GIMP prints warnings such as `g_object_unref: assertion … failed` even in
successful runs. **Only a line starting with `FAILED:` indicates a failure**, in
which case the exit code is 1.

| Symptom | Solution |
| --- | --- |
| `gimp-console-3.0 is required but was not found` | Install GIMP 3, or set `GIMP` to its console binary. |
| `Skipping build/… (already exists)` | Clean the output first with `./project.sh <project> <format> clean`. |
| `'NoneType' object has no attribute 'create_config'` | GIMP lacks the `avif` or `heif` encoder; see [Requirements](#requirements). |
| `project not found: …/scripts/nature-fern` | The script must be named after the last part of its folder, here `fern.py`. |
| The usage message instead of a build | The project or the format is misspelled. Give the full name, such as `cyberpunk-butterfly00`. |

## License

The scripts and the files in `gallery/` are released under the [MIT License](LICENSE).
[GIMP](https://www.gimp.org/about/COPYING) (GNU GPL, its `libgimp` under the
LGPL) and [GEGL](https://gegl.org/) (GNU LGPL) are not part of this repository.
Images you create with GIMP belong to you.
