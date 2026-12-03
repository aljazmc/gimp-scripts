"""No layer of a project is fully transparent, nor one flat color, which
would be a leftover fill.

Needs gimp-console-3.0 on the PATH; skipped without it.

Run: python3 -m unittest discover tests/py -p test_layers_are_not_empty.py
"""
import unittest

import gimp
from probe_image import PROBE


@unittest.skipIf(gimp.skip_reason(), gimp.skip_reason())
class LayersAreNotEmptyTest(unittest.TestCase):

    def test_layers_are_not_empty(self):
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                image = gimp.probed(project, PROBE)
                for layer in image["layers"]:
                    if layer["group"]:
                        continue
                    if layer["alpha"] is not None:
                        self.assertGreater(layer["alpha"], 0.0001,
                                           f"{layer['name']} is fully transparent")
                    else:
                        # an opaque layer of one flat color is a leftover fill
                        self.assertGreater(layer["value_std"], 0,
                                           f"{layer['name']} is one flat color")
