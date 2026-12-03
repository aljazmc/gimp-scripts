"""Hiding any layer of a project visibly changes its picture: a layer that
changes nothing is covered, see-through or empty.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_every_layer_shows.py
"""
import unittest

import gimp
from probe_render import LAYER_MIN, changed, load, rendered


@unittest.skipIf(gimp.skip_reason() or not gimp.pillow(),
                 gimp.skip_reason() or "needs Pillow")
class EveryLayerShowsTest(unittest.TestCase):

    def test_every_layer_shows(self):
        # a layer that changes nothing is covered, see-through or empty
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                render = rendered(project)
                for name, path in render["layers"].items():
                    share = changed(render["image"], load(path))
                    self.assertGreater(share, LAYER_MIN,
                                       f"hiding the layer {name} changes {share:.2%} of the picture")
