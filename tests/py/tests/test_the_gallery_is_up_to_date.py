"""The pictures of a project in gallery/ match its painting.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_the_gallery_is_up_to_date.py
"""
import unittest

import gimp
from probe_render import GALLERY_MAX, difference, load, luminance, rendered


@unittest.skipIf(gimp.skip_reason() or not gimp.pillow(),
                 gimp.skip_reason() or "needs Pillow")
class TheGalleryIsUpToDateTest(unittest.TestCase):

    def test_the_gallery_is_up_to_date(self):
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                render = rendered(project)
                for path in sorted((gimp.ROOT / "gallery").glob(f"{project}.*")):
                    shown = load(path).resize(render["image"].size)
                    mean = luminance(difference(render["image"], shown)).mean[0]
                    self.assertLess(mean, GALLERY_MAX, f"{path.name} no longer matches the painting")
