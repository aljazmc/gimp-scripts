import os
import runpy
import sys

import gi

gi.require_version("Gimp", "3.0")

from gi.repository import Gimp, Gio, GObject

GIMP_VERSION = (Gimp.MAJOR_VERSION, Gimp.MINOR_VERSION)


def project_script():
    """The script of the project named by the PROJECT environment variable,
    which builds its image: scripts/<theme>-<name>/<name>.py, from the root of
    the repository, where project.sh runs GIMP."""
    project = os.environ.get("PROJECT")
    if not project:
        sys.exit("usage: PROJECT=<project> gimp-console-3.0 -i "
                 "--batch-interpreter=python-fu-eval -b - --quit < <script>")
    script = os.path.join(os.path.abspath("scripts"), project,
                          project.rsplit("-", 1)[-1] + ".py")
    if not os.path.isfile(script):
        sys.exit(f"project not found: {os.path.dirname(script)}")
    return script


def square(image, size):
    """Crop the image to a centered square and scale it to size x size."""
    side = min(image.get_width(), image.get_height())
    image.crop(side, side,
               (image.get_width() - side) // 2,
               (image.get_height() - side) // 2)
    image.scale(size, size)


def int32_array(values):
    value = GObject.Value(Gimp.Int32Array)
    Gimp.value_set_int32_array(value, values)
    return value.get_boxed()


def export(procedure, image, filepath, **settings):
    """Run a file export (or save) procedure non-interactively.

    Keyword arguments are procedure settings, with "_" standing for "-",
    e.g. include_exif=True sets "include-exif". Lists become int32 arrays.
    """
    proc = Gimp.get_pdb().lookup_procedure(procedure)
    config = proc.create_config()
    config.set_property("run-mode", Gimp.RunMode.NONINTERACTIVE)
    config.set_property("image", image)
    config.set_property("file", Gio.File.new_for_path(filepath))
    for key, value in settings.items():
        if isinstance(value, list):
            value = int32_array(value)
        config.set_property(key.replace("_", "-"), value)

    result = proc.run(config)
    if result.index(0) != Gimp.PDBStatusType.SUCCESS:
        sys.exit(f"{procedure} failed for {filepath}: {result.index(0)}")

    image.delete()


image, output = runpy.run_path(project_script())["load_project"]("build")

square(image, 256)

# GIMP 3.2 refuses to export without hot spots, and 3.0 crashes with them
hot_spots = {}
if GIMP_VERSION >= (3, 2):
    hot_spots = {"hot_spot_x": [128], "hot_spot_y": [128]}

export("file-ani-export", image, output + ".ani",
       cursor_name="butterfly",
       author_name="gimp-scripts",
       default_delay=8,
       **hot_spots)
