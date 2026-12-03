"""Every project paints an image wider and taller than nothing.

Needs gimp-console-3.0 on the PATH; skipped without it.

Run: python3 -m unittest discover tests/py -p test_image_has_a_size.py
"""
import unittest

import gimp
from probe_image import PROBE


@unittest.skipIf(gimp.skip_reason(), gimp.skip_reason())
class ImageHasASizeTest(unittest.TestCase):

    def test_image_has_a_size(self):
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                image = gimp.probed(project, PROBE)
                width, height = image["size"]
                self.assertGreater(width, 0)
                self.assertGreater(height, 0)
