# Scripting GIMP 3 in Python, without a window

What these scripts rely on, in one place: how to run Python in GIMP 3 from
the command line, paint an image and export it. GIMP 3 has a new Python API,
built on GObject Introspection, so examples written for GIMP 2 and its
`gimpfu` module don't apply. Everything here works with GIMP 3.0.4 and 3.2,
the versions that CI and the images test (see the README).

## Run Python in GIMP from a shell

```sh
PYTHONPATH=scripts gimp-console-3.0 -i -d -f -s -n -c \
    --batch-interpreter=python-fu-eval -b - --quit < script.py
```

- `gimp-console` is GIMP without its user interface; `-i` makes sure of it.
- `-d -f` skip brushes, gradients, palettes, patterns and fonts, which saves
  seconds a start. GIMP then warns about missing resources: harmless.
- `-n` starts a new GIMP even if one is open, so a batch never ends up in the
  window you are working in.
- `--batch-interpreter=python-fu-eval -b -` runs the Python of standard input
  and `--quit` ends GIMP afterwards. A failed procedure raises nothing, so
  check the result of each one and `sys.exit()` with a message when it fails,
  as `scripts/common.py` does: `gimp-console` then exits non-zero.
- Every start costs about four seconds, so do as much as you can in one.

## Imports

```python
import gi
gi.require_version("Gimp", "3.0")
gi.require_version("Gegl", "0.4")
from gi.repository import Gegl, Gimp, Gio
```

Ask for the version before importing, or GObject Introspection warns and
takes whatever it finds.

## Paint an image

```python
image = Gimp.Image.new(1920, 1080, Gimp.ImageBaseType.RGB)
layer = Gimp.Layer.new(image, "Sky", 1920, 1080, Gimp.ImageType.RGBA_IMAGE,
                       100.0, Gimp.LayerMode.NORMAL)
image.insert_layer(layer, None, 0)   # no parent group, on top
```

- **Colours** are `Gegl.Color` objects, made from CSS strings:
  `Gimp.context_set_foreground(Gegl.Color.new("#ff2975"))`. GIMP 2's `Gimp.RGB`
  and colour tuples are gone.
- **The context** holds what the tools would: foreground, background,
  gradient, line width, antialiasing, feathering. Set it before each fill or
  stroke, as nothing is reset between calls (`butterfly00.py` sets
  antialiasing on and feathering off once, when it makes the image).
- **Selections** are made on the image and combined with `Gimp.ChannelOps`:
  `image.select_ellipse(Gimp.ChannelOps.REPLACE, x, y, w, h)`, then
  `INTERSECT`, `SUBTRACT` or `ADD` with the next one. Fills stay inside the
  selection; `Gimp.Selection.none(image)` ends it, which is easy to forget.
- **Gradients**: `Gimp.context_set_gradient_fg_bg_rgb()` and then
  `layer.edit_gradient_fill(Gimp.GradientType.LINEAR, 0.0, False, 1, 0.0,
  True, x1, y1, x2, y2)`.
- **Paths** are `Gimp.Path` (GIMP 2 called them vectors): `Gimp.Path.new(image,
  name)`, `image.insert_path(path, None, 0)`, then
  `path.bezier_stroke_new_moveto(x, y)` and `path.bezier_stroke_cubicto(stroke,
  ...)` for each segment. `layer.edit_stroke_item(path)` strokes it with the
  context's colour and width; `image.select_item(Gimp.ChannelOps.REPLACE,
  path)` turns it into a selection.
- **Filters** are GEGL operations:
  `Gimp.DrawableFilter.new(layer, "gegl:gaussian-blur", "")`, set their
  options on `filter.get_config()`, and `layer.merge_filter(filter)` applies
  it. A glow is a copy of a layer, blurred and set to
  `Gimp.LayerMode.ADDITION`.

## Export through the PDB

Every file format is a procedure of the procedural database (PDB), e.g.
`file-png-export`, `file-jpeg-export` or `gimp-xcf-save`. Look it up, fill in
its config and run it:

```python
proc = Gimp.get_pdb().lookup_procedure("file-png-export")
config = proc.create_config()
config.set_property("run-mode", Gimp.RunMode.NONINTERACTIVE)
config.set_property("image", image)
config.set_property("file", Gio.File.new_for_path("build/out.png"))
config.set_property("compression", 9)
result = proc.run(config)
if result.index(0) != Gimp.PDBStatusType.SUCCESS:
    sys.exit(f"export failed: {result.index(0)}")
```

- `NONINTERACTIVE` matters: without it a procedure may wait for a dialog
  that never comes.
- The names of the settings are those of the procedure's arguments, with
  hyphens. List them with
  `[a.get_name() for a in proc.get_arguments()]`.
- An array setting, such as the sizes of an icon, needs a `Gimp.Int32Array`;
  `int32_array()` of `scripts/common.py` makes one from a list.
- `lookup_procedure()` returns `None` when GIMP has no such procedure, most
  often because the format's encoder isn't installed (`avif` and `heif` on
  Debian and Ubuntu need `libheif-plugin-aomenc` and `libheif-plugin-x265`).
  The next call then fails with
  `'NoneType' object has no attribute 'create_config'`.
- Most formats hold one layer: flatten the image first
  (`image.flatten()`), or exporters turn layers into pages, frames or icons.
  Keep the layers for `xcf`, `psd` and `ora`.
- Delete the image when done (`image.delete()`) if the same GIMP goes on.

## See it in this repository

- `scripts/common.py`: loading a project and `export()`, about eighty lines.
- `scripts/cyberpunk-butterfly00/butterfly00.py`: layers, gradients,
  selections, paths, a blur and a glow.
- `scripts/export<format>.py`: the procedure and its settings for each of the
  fifty formats.
- `tests/py/gimp.py`: running a probe in GIMP and reading its measurements
  back into a test on plain Python.
