"""The layers of every project have names, none twice and none of GIMP's
defaults: psd, ora and xcf keep the layers by name.

Needs gimp-console-3.0 on the PATH; skipped without it.

Run: python3 -m unittest discover tests/py -p test_layers_have_names_of_their_own.py
"""
import unittest

import gimp
from probe_image import PROBE


@unittest.skipIf(gimp.skip_reason(), gimp.skip_reason())
class LayersHaveNamesOfTheirOwnTest(unittest.TestCase):

    def test_layers_have_names_of_their_own(self):
        # psd, ora and xcf keep the layers by name
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                image = gimp.probed(project, PROBE)
                names = [layer["name"] for layer in image["layers"]]
                self.assertTrue(names, "no layers")
                self.assertEqual(len(names), len(set(names)), f"layer names repeat: {names}")
                generic = [n for n in names if n.lower().startswith(("layer", "new layer", "background"))]
                self.assertEqual(generic, [], "layers left with GIMP's default names")
