"""No layer of a project is hidden or has opacity 0: the flattened
exports drop such a layer.

Needs gimp-console-3.0 on the PATH; skipped without it.

Run: python3 -m unittest discover tests/py -p test_layers_are_visible.py
"""
import unittest

import gimp
from probe_image import PROBE


@unittest.skipIf(gimp.skip_reason(), gimp.skip_reason())
class LayersAreVisibleTest(unittest.TestCase):

    def test_layers_are_visible(self):
        # a hidden or fully see-through layer is dropped by the flattened exports
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                image = gimp.probed(project, PROBE)
                for layer in image["layers"]:
                    self.assertTrue(layer["visible"], f"{layer['name']} is hidden")
                    self.assertGreater(layer["opacity"], 0, f"{layer['name']} has opacity 0")
