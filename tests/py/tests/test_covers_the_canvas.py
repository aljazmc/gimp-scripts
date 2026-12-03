"""The picture of every project covers its canvas, without transparent
holes.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_covers_the_canvas.py
"""
import unittest

import gimp
from probe_render import TRANSPARENT_MAX, rendered


@unittest.skipIf(gimp.skip_reason() or not gimp.pillow(),
                 gimp.skip_reason() or "needs Pillow")
class CoversTheCanvasTest(unittest.TestCase):

    def test_covers_the_canvas(self):
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                render = rendered(project)
                image = render["image"]
                transparent = image.getchannel("A").histogram()[0] / (image.width * image.height)
                self.assertLessEqual(transparent, TRANSPARENT_MAX,
                                     f"{transparent:.1%} of the canvas is transparent")
