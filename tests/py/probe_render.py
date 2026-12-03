"""What the test_* files about the picture measure, and their limits: every
project flattened by GIMP at a quarter of its size, with and without each
layer (see gimp.py), once per test run. Needs Pillow."""
import tempfile
from pathlib import Path

import gimp

SCALE = 4  # render at a quarter of the size
# share of fully transparent pixels: above, the canvas has holes
TRANSPARENT_MAX = 0.01
# mean luminance (0..255): below is black, above is washed out
DARK, BRIGHT = 5, 230
# standard deviation of luminance: below is a flat, featureless picture
CONTRAST_MIN = 10
# share of pixels that visibly change (by more than 16 of 255) when a layer is
# hidden: below, it adds nothing
LAYER_MIN = 0.001
# mean difference from the picture in gallery/: above, the gallery is stale
GALLERY_MAX = 2.0
# largest difference between two runs: gradients are dithered with random
# noise of one level against banding, anything more is a real change
RERUN_MAX = 2

PROBE = f'''
image = build(flatten=False)
width, height = image.get_width() // {SCALE}, image.get_height() // {SCALE}
result = {{"size": [image.get_width(), image.get_height()],
          "full": png(image, "full", width, height), "layers": {{}}}}
for layer in image.get_layers():
    layer.set_visible(False)
    result["layers"][layer.get_name()] = png(image, "without-" + str(len(result["layers"])),
                                             width, height)
    layer.set_visible(True)
emit(result)
'''


# the pictures of the probes, removed when the test run ends
PICTURES = tempfile.TemporaryDirectory()


def load(path):
    from PIL import Image
    with Image.open(path) as image:
        return image.convert("RGBA")


def luminance(image):
    from PIL import ImageStat
    return ImageStat.Stat(image.convert("L"))


def difference(a, b):
    from PIL import ImageChops
    return ImageChops.difference(a.convert("RGB"), b.convert("RGB")).convert("L")


def changed(a, b):
    d = difference(a, b)
    return sum(d.histogram()[17:]) / (d.width * d.height)


@gimp.once
def rendered(project):
    """The picture of the project, and the pictures without each layer, once
    per test run: {"size", "image", "full", "layers": {name: path}}."""
    folder = Path(PICTURES.name, project)
    folder.mkdir()
    result = gimp.probe(project, PROBE, tmp=folder)
    result["image"] = load(result["full"])
    return result
