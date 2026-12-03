"""A project paints the same picture every time, apart from the dithering of
gradients, one level of random noise against banding.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_paints_the_same_picture_every_time.py
"""
import tempfile
import unittest

import gimp
from probe_render import PROBE, RERUN_MAX, difference, load, rendered


@unittest.skipIf(gimp.skip_reason() or not gimp.pillow(),
                 gimp.skip_reason() or "needs Pillow")
class PaintsTheSamePictureEveryTimeTest(unittest.TestCase):

    def test_paints_the_same_picture_every_time(self):
        for project in gimp.each_project(self):
            with self.subTest(project=project), tempfile.TemporaryDirectory() as tmp:
                render = rendered(project)
                again = load(gimp.probe(project, PROBE.split("for layer")[0] + "emit(result)\n",
                                        tmp=tmp)["full"])
                histogram = difference(render["image"], again).histogram()
                largest = max(level for level, count in enumerate(histogram) if count)
                self.assertLessEqual(largest, RERUN_MAX,
                                     f"a second run painted another picture (off by {largest})")
