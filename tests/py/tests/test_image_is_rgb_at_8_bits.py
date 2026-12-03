"""Every project paints an RGB image at 8 bits a channel, what the 8-bit
formats (png, jpg, gif, ico...) expect, without dithering.

Needs gimp-console-3.0 on the PATH; skipped without it.

Run: python3 -m unittest discover tests/py -p test_image_is_rgb_at_8_bits.py
"""
import unittest

import gimp
from probe_image import PROBE


@unittest.skipIf(gimp.skip_reason(), gimp.skip_reason())
class ImageIsRgbAt8BitsTest(unittest.TestCase):

    def test_image_is_rgb_at_8_bits(self):
        # what the 8-bit formats (png, jpg, gif, ico...) expect, without dithering
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                image = gimp.probed(project, PROBE)
                self.assertEqual(image["base"], "rgb")
                self.assertIn(image["precision"], ("u8-non-linear", "u8-perceptual", "u8-gamma"),
                              "8 bits a channel")
