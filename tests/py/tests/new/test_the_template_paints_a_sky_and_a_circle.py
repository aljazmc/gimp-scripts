"""scripts/template.py, the picture a new project starts from, paints a full HD
image of two layers in GIMP: a sky from dark to light blue and an orange
circle in the middle.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_the_template_paints_a_sky_and_a_circle.py
"""
import tempfile
import unittest

import gimp
from probe_render import load


@unittest.skipIf(gimp.skip_reason(), gimp.skip_reason())
@unittest.skipUnless(gimp.pillow(), "needs Pillow")
class TheTemplatePaintsASkyAndACircleTest(unittest.TestCase):

    PROBE = """
import template
image = template.template()
emit({"size": [image.get_width(), image.get_height()],
      "layers": [layer.get_name() for layer in image.get_layers()],
      "picture": png(image, "template", image.get_width() // 4, image.get_height() // 4)})
"""

    def assertColor(self, actual, expected, tolerance=24):
        for a, e in zip(actual[:3], expected):
            self.assertLessEqual(abs(a - e), tolerance, f"{actual[:3]} is not near {expected}")

    def test_the_template_paints_a_sky_and_a_circle(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = gimp.probe("template", self.PROBE, tmp=tmp)
            self.assertEqual(result["size"], [1920, 1080])
            self.assertEqual(result["layers"], ["Circle", "Sky"])
            picture = load(result["picture"])
            width, height = picture.size
            self.assertColor(picture.getpixel((width // 2, height // 2)), (0xfc, 0xa3, 0x11))
            self.assertColor(picture.getpixel((2, 2)), (0x14, 0x21, 0x3d))
            self.assertColor(picture.getpixel((2, height - 3)), (0x3a, 0x6e, 0xa5))
