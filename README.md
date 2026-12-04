# gimp-scripts

[![CI](https://github.com/aljazmc/gimp-scripts/actions/workflows/ci.yml/badge.svg)](https://github.com/aljazmc/gimp-scripts/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![GIMP 3](https://img.shields.io/badge/GIMP-3-5c5543?logo=gimp&logoColor=white)](https://www.gimp.org/)
[![Python 3](https://img.shields.io/badge/Python-3-3776ab?logo=python&logoColor=white)](https://developer.gimp.org/api/3.0/libgimp/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![ShellCheck](https://img.shields.io/badge/ShellCheck-checked-4eaa25?logo=gnubash&logoColor=white)](https://www.shellcheck.net/)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-fe5196?logo=conventionalcommits&logoColor=white)](https://www.conventionalcommits.org/)

Raster images painted as code. Python scripts paint with layers, paths,
gradients, selections and GEGL filters in GIMP 3 through its
`gi.repository.Gimp` API, and a shell script exports the result with GIMP to
PNG, JPEG, Photoshop, icons, brushes and more, 50 formats in all.

![cyberpunk-butterfly00: a neon butterfly over a synthwave grid and a striped sun](gallery/cyberpunk-butterfly00.png)

## Gallery

The same image in two of the less usual formats, and its siblings:

| ASCII art, `txt` | Icon, `ico` |
| --- | --- |
| ![The butterfly as 80×45 characters](gallery/cyberpunk-butterfly00-txt.png) | ![The butterfly as a 256×256 icon](gallery/cyberpunk-butterfly00-ico.png) |

- [The vector drawing](https://github.com/aljazmc/inkscape-scripts/blob/main/gallery/cyberpunk-butterfly00.svg)
  in inkscape-scripts, with the coordinates this image was painted from.
- [The animated 3D scene](https://github.com/aljazmc/blender-scripts/blob/main/gallery/cyberpunk-butterfly00.gif)
  in blender-scripts.

The picture of the ASCII art shows the text of
`build/cyberpunk-butterfly00.txt`, and the one of the icon the contents of the
`.ico` file.

## Features

- **Images from code.** A project returns a layered `Gimp.Image`, painted
  with the same tools a person would use in GIMP.
- **50 outputs.** 49 export formats, from PNG, JPEG and WebP to Photoshop,
  OpenRaster, icons, cursors, brushes, ASCII art and a C header, plus
  GIMP's own `xcf`.
- **Sensible defaults per format.** Layers are flattened where an exporter
  would otherwise turn them into pages or frames, kept in `xcf`, `psd` and
  `ora`, and icons and brushes are cropped and scaled to 256×256.
- **Headless and safe.** GIMP runs without a user interface and never hands
  the batch over to a running GIMP.
- **One subject in three tools.** The butterfly is also an SVG drawing in
  [inkscape-scripts](https://github.com/aljazmc/inkscape-scripts) and an
  animated 3D scene in
  [blender-scripts](https://github.com/aljazmc/blender-scripts), with the
  same coordinates.

## Quick start

```sh
git clone https://github.com/aljazmc/gimp-scripts.git
cd gimp-scripts
./project.sh cyberpunk-butterfly00 png
```

The image is written to `build/cyberpunk-butterfly00.png`.

## Requirements

The scripts are for GIMP 3, not GIMP 2, whose Python API is a different one. They
are tested with GIMP 3.0.4 (Debian 13) and 3.2.2 (Ubuntu 26.04).

| Requirement | Notes |
| --- | --- |
| GIMP 3.0 or 3.2 | `gimp-console-3.0` on the `PATH`; set `GIMP` to use another name, e.g. `GIMP=gimp-console-3.2` |

GIMP brings its Python plug-in support, so nothing else needs to be
installed, except on Debian and Ubuntu the encoders of `avif` and `heif`:
`libheif-plugin-aomenc` and `libheif-plugin-x265`.

### With Docker

The image [aljazmc/gimp-debian](https://hub.docker.com/r/aljazmc/gimp-debian)
holds GIMP 3.0 with every encoder that the formats need. From the root of the
repository:

```sh
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/repo" -w /repo \
    aljazmc/gimp-debian:3.0.4 ./project.sh cyberpunk-butterfly00 png
```

## Usage

<!-- readme: skip -->
```sh
./project.sh new <project>             # make a project from a template
./project.sh <project> <format>        # build one format
./project.sh <project> all             # build every format
./project.sh all <format>              # build every project
./project.sh <project> <format> clean  # remove one output
./project.sh <project> clean           # remove all outputs of a project
./project.sh clean                     # remove build/ and xcf/
```

Outputs go to `build/<project>.<format>`, and `xcf` outputs to
`xcf/<project>.xcf`. Existing outputs are skipped, so clean them to
rebuild. The script can be run from any directory. Without arguments, it
prints the usage with every format and the first ten projects.

### Formats

| Kind | Formats |
| --- | --- |
| Images | `png` `jpg` `webp` `avif` `heif` `jxl` `qoi` `gif` `bmp` `tif` `tga` `pcx` `ras` `sgi` `xwd` `pix` `ff` `dds` `exr` `hdr` `pfm` `fits` `dcm` |
| Bitmaps and maps | `pbm` `pgm` `ppm` `pnm` `pam` `xbm` `xpm` |
| Documents | `pdf` `ps` `eps` |
| Layered | `psd` `ora` `xcf` |
| Icons, cursors, brushes, patterns | `ico` `icns` `cur` `ani` `xmc` `gbr` `gih` `pat` |
| Animation and other | `fli` `cel` `data` `h` `html` `txt` |

- Most formats get the full image, flattened into one layer so that
  exporters don't turn layers into pages, frames or icons.
- `xcf`, `psd` and `ora` keep the layers, to open and edit the image later.
- Icons, cursors, brushes and patterns (`ani cur gbr gih icns ico pat xmc`)
  are cropped to a centered square and scaled to 256×256, `icns` to
  1024×1024, the largest macOS icon.
- Some formats are scaled down to a sensible size: `fli` to 1024×576, `h`
  (a C header) to 256×144, `html` (colored characters) to 192×108 and `txt`
  (ASCII art) to 160×90, which makes 80×45 characters.

## How it works

```
project.sh ──> gimp-console-3.0 -i --batch-interpreter=python-fu-eval
                                    │ < scripts/export<format>.py
                                    ▼
                             scripts/common.py
                                    │ load_project()
                                    ▼
      scripts/<project>/<name>.py: <name>() -> Gimp.Image
                                    │ export()
                                    ▼
             file-<format>-export procedure, run non-interactively
```

- `project.sh` checks the arguments and pipes `scripts/export<format>.py`
  (or `scripts/savexcf.py`) into GIMP's Python batch interpreter, with
  `PROJECT=<project>` and `PYTHONPATH=scripts`. GIMP starts without a user
  interface, fonts and data (`-i -d -f`), and never hands the batch over to
  a running GIMP (`-n`).
- `scripts/common.py` imports the project, calls its function and flattens
  the image unless the format keeps layers. Its `export()` looks up a file
  procedure in the PDB, sets its options and runs it.
- Each `scripts/export<format>.py` names the procedure and its options for
  one format, such as JPEG quality or WebP compression.

[docs/gimp3-python.md](docs/gimp3-python.md) gathers what the scripts rely on
for scripting GIMP 3 in Python without a window: the batch options, painting
with layers, selections, paths and GEGL filters, and exporting through the
PDB.

## Projects

A project is a folder `scripts/<theme>-<name>/` holding `<name>.py` with a
function `<name>()` that returns a `Gimp.Image`, painted with layers,
paths, gradients, selections and GEGL filters:

```
scripts/cyberpunk-butterfly00/
└── butterfly00.py   # butterfly00() returns the layered image
```

The last part of the folder name is the module and function name, so it
must be a valid Python name. A project needs nothing outside its folder.

`./project.sh new example-shape00` starts a project: it makes
`scripts/example-shape00/` with a minimal `shape00.py` that
builds right away
(a circle on a gradient, in two layers), to be changed into the real thing.

`cyberpunk-butterfly00` is a 1920×1080 neon butterfly over a synthwave grid
and a striped sun. It is the raster version of the drawing in
[inkscape-scripts](https://github.com/aljazmc/inkscape-scripts), with the
same coordinates: paths are stroked onto their own layers, and the glow is
a blurred copy of each layer, blended underneath. The image above was
exported with `./project.sh cyberpunk-butterfly00 png`.

Themes such as `cyberpunk`, `steampunk`, `nature` and historical eras are
work in progress and kept out of the repository by `.gitignore` until they
are ready.

## Troubleshooting

**`gimp-console-3.0 is required but was not found`.** GIMP is not installed, or
its console has another name, as with GIMP 3.2. Name it in `GIMP`:
`GIMP=gimp-console-3.2 ./project.sh cyberpunk-butterfly00 png`.

**`Skipping build/cyberpunk-butterfly00.png (already exists)`, and nothing is
built.** Existing outputs are kept, with exit code 0, even after their scripts
change. Clean the output first:

```sh
./project.sh cyberpunk-butterfly00 png clean
./project.sh cyberpunk-butterfly00 png
```

**`AttributeError: 'NoneType' object has no attribute 'create_config'`, then
`FAILED: exportavif` or `FAILED: exportheif`.** GIMP has no export procedure for
the format, because its encoder is missing. On Debian and Ubuntu install
`libheif-plugin-aomenc` for `avif` and `libheif-plugin-x265` for `heif`.

**Warnings such as `script_fu_add_resource_arg declared resource name is invalid`
or `g_object_unref: assertion 'G_IS_OBJECT (object)' failed`.** GIMP prints them
in successful runs too, as it starts without its brushes and gradients. Only a
line that starts with `FAILED:` means that an export failed, and the exit code is
then 1.

**`ModuleNotFoundError: No module named 'fern'`.** The project's folder doesn't
hold the module it is named after: `scripts/nature-fern/` needs `fern.py` with a
function `fern()`.

**The usage is printed instead of building.** The project or the format is
misspelled. Name a project by its whole folder, `cyberpunk-butterfly00` rather
than `butterfly00`.

**`all` takes minutes.** Every format starts GIMP anew, which takes about four
seconds each, so all 50 take three to four minutes. Name one format while you
work on an image.

## Tests

```sh
for test in $(find tests/sh -name 'test_*.sh'); do bash "$test"; done   # project.sh
python3 -m unittest discover tests/py   # the scripts and the images
.github/test_per_fix.sh                 # every fix since 4 December 2026 has a test
```

The tests are split by language: `tests/sh/` tests `project.sh` with bash,
`tests/py/` tests the Python scripts and the images they paint. None of them
writes outputs into the repository.

The tests of `project.sh` run it in a temporary sandbox, with a few fake
projects and export scripts and a stand-in for `gimp-console-3.0` (see
`tests/sh/lib.sh` and `tests/sh/fake/`), so they paint nothing and never touch `build/` or
`xcf/`:

- `tests/sh/test_project.sh` checks that `project.sh` rejects bad arguments
  with its usage and exit code 1.
- `tests/sh/test_new.sh` checks that `project.sh new` makes a valid project
  from `scripts/template.py` and rejects names that can't be one (see
  `scripts/name_taken.py`).
- `tests/sh/test_formats.sh` checks that the formats of `project.sh`, the
  exporters in `scripts/` and this README agree: every format has an
  exporter that writes its own file, every exporter is listed, the Formats
  table names every format, the count of formats is right, and only `xcf`,
  `psd` and `ora` keep the layers.
- `tests/sh/test_outputs.sh` checks the names of the outputs, as described
  under Usage, through the `clean` commands.
- `tests/sh/test_run.sh` checks that `project.sh` runs the console GIMP
  with the batch options, the export script on stdin, the project in
  `PROJECT` and `scripts/` on the `PYTHONPATH`, for one project and for
  `all`, from any directory; that it skips existing outputs, reports a
  failed export with exit code 1 and stops when GIMP is missing.
- `tests/sh/test_next_version.sh` and `tests/sh/test_release_notes.sh` check
  the version that the commits ask for and the notes of a release.
- `tests/sh/github/test_per_fix/` checks `.github/test_per_fix.sh`, which CI
  runs: every `fix:` commit since 4 December 2026 changes a file under
  `tests/`, the test that failed before the fix. One test a file, in a
  throwaway git repository (`tests/sh/helpers/history.sh`).

The Python tests run on plain Python, one test a file in `tests/py/tests/`,
so a failure names the one thing that broke; run one with e.g.
`python3 -m unittest discover tests/py -p test_layers_are_visible.py`. The
code they share lives next to them in `tests/py/`. The test of
`scripts/common.py` needs GIMP's Python bindings; the others run their probes
inside `gimp-console-3.0`, as `project.sh` runs an export script, check the
results with Pillow, and are skipped without them (see `tests/py/gimp.py`).
The tests that check the same measurements share one probe of each project
per run (`tests/py/probe_*.py`), and a project that fails to paint fails on
its own:

- `test_square_crops_the_center_and_scales`: `square()` crops the center of
  an image and scales it, with a stand-in for `Gimp.Image`.
- The image before it is flattened (`probe_image.py`):
  `test_image_is_rgb_at_8_bits`, `test_image_has_a_size`, and layers
  with names of their own, not GIMP's defaults
  (`test_layers_have_names_of_their_own`), `test_layers_are_visible` (not
  see-through), `test_layers_lie_on_the_canvas` and
  `test_layers_are_not_empty`.
- The picture, flattened at a quarter of its size (`probe_render.py`):
  `test_covers_the_canvas`, `test_is_exposed_and_has_contrast`,
  `test_every_layer_shows` (hiding any layer visibly changes the picture),
  `test_paints_the_same_picture_every_time` (apart from the one level of
  random dithering GIMP adds to gradients) and
  `test_the_gallery_is_up_to_date`.
- What `project.sh new` builds on (`tests/py/tests/new/`): the names
  `scripts/name_taken.py` refuses (a keyword, a module of Python or of
  `scripts/`) and lets pass (a free name, a folder without `__init__.py`),
  run in the test's own process (`name_taken.py`) so coverage counts them,
  and `test_the_template_paints_a_sky_and_a_circle`, which paints
  `scripts/template.py` in GIMP and checks its size, layers and colours.
- The exports (`export_checks.py`): `test_exports_are_valid` runs every
  export script in one GIMP session on a temporary copy of `scripts/` and
  checks each file by what is inside it: the format's signature and the
  size this README promises (the full image, icons cropped to a square,
  `fli`, `h`, `html` and `txt` scaled down), the layers of `psd`, `ora` and
  `xcf` by name, and the rows and characters of the `html` and `txt`
  pictures. It takes about a minute and a half a project.
  `test_every_format_has_a_check` makes sure a new format can't go
  untested.

Lint the code with [ShellCheck](https://www.shellcheck.net/) and
[Ruff](https://docs.astral.sh/ruff/):

```sh
shellcheck project.sh tests/sh/fake/* .github/*.sh
find tests/sh -name '*.sh' -print0 | xargs -0 shellcheck -x
ruff check .
```

GitHub Actions runs the linters, the tests and a build of every format on every
push and pull request, and once a week, see
[.github/workflows/ci.yml](.github/workflows/ci.yml). Its `test-readme` job runs
the commands of this README with `tests/py/readme_commands.py`: every `sh` block
must succeed, except one after `<!-- readme: skip -->` and, where there is no
Docker, the `docker run` ones. The jobs that need GIMP run in a container of
`aljazmc/gimp-debian`, pinned by tag and digest, with GIMP 3.0.4, and check
that it is a 3.0 or 3.2 release (see `.github/check_gimp.sh`). Dependabot
proposes updates of the actions every month; the runner is pinned to
`ubuntu-26.04`, and the images by hand.

The `test-python` job runs the Python tests under
[coverage.py](https://coverage.readthedocs.io/), in GIMP's Python too, and
puts how much of `scripts/` they reach in its summary; run
`.github/coverage.sh` for the same on localhost. The exporters are left out:
`project.sh` hands them to GIMP on stdin, so their lines have no file to count
against, and each is one call of `export()` of `common.py`, which counts.

### Releases

The commits follow [Conventional Commits](https://www.conventionalcommits.org/).
After CI passes on `main`,
[.github/workflows/tag.yml](.github/workflows/tag.yml) tags the version they
ask for (`feat` raises the minor version, `fix` and the others the patch, a
breaking change the major; see `.github/next_version.sh`), and
[.github/workflows/release.yml](.github/workflows/release.yml) builds every
format of every image from the tag in the same container and publishes the
PNG and the XCF, and a zip with all of them, as a release, with notes written
from the commits since the version before (see `.github/release_notes.sh`).

### CI on localhost

[act](https://github.com/nektos/act) runs the same jobs on localhost, e.g. as the
`gh act` extension of the GitHub CLI:

<!-- readme: skip -->
```sh
gh act                    # every job
gh act -j test-python     # one job
```

The jobs that need GIMP run in `aljazmc/gimp-debian`, the others in
`aljazmc/actions-debian`, pinned by tag and digest in `.actrc`
(`aljazmc/gimp-debian:3.0.4-20261130` and `aljazmc/actions-debian:13.8-20261130`): raise them there by hand,
to a tag and digest on Docker Hub. On GitHub every job runs on `ubuntu-26.04`,
and the actions are pinned by commit.

## License

The scripts are licensed under the [MIT License](LICENSE). The files in
`gallery/` were made with them and are under the same license.

The scripts drive software that is not part of this repository and has
licenses of its own:

- [GIMP](https://www.gimp.org/about/COPYING) is free software under the GNU
  General Public License, version 3 or later. The `libgimp` library that
  plug-ins and these scripts call is licensed under the GNU Lesser General
  Public License, version 3 or later, so scripts that use it may have any
  license. Whatever you make with GIMP is yours, and the GPL does not apply
  to it.
- [GEGL](https://gegl.org/), GIMP's image processing engine, is licensed
  under the GNU LGPL, version 3 or later.
