"""The picture of every project is neither black nor washed out, and has
contrast.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_is_exposed_and_has_contrast.py
"""
import unittest

import gimp
from probe_render import BRIGHT, CONTRAST_MIN, DARK, luminance, rendered


@unittest.skipIf(gimp.skip_reason() or not gimp.pillow(),
                 gimp.skip_reason() or "needs Pillow")
class IsExposedAndHasContrastTest(unittest.TestCase):

    def test_is_exposed_and_has_contrast(self):
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                render = rendered(project)
                stat = luminance(render["image"])
                self.assertGreater(stat.mean[0], DARK, "the picture is black")
                self.assertLess(stat.mean[0], BRIGHT, "the picture is washed out")
                self.assertGreater(stat.stddev[0], CONTRAST_MIN, "the picture is flat")
