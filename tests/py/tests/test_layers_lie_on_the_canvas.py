"""Every layer of a project lies, at least in part, on the canvas.

Needs gimp-console-3.0 on the PATH; skipped without it.

Run: python3 -m unittest discover tests/py -p test_layers_lie_on_the_canvas.py
"""
import unittest

import gimp
from probe_image import PROBE


@unittest.skipIf(gimp.skip_reason(), gimp.skip_reason())
class LayersLieOnTheCanvasTest(unittest.TestCase):

    def test_layers_lie_on_the_canvas(self):
        for project in gimp.each_project(self):
            with self.subTest(project=project):
                image = gimp.probed(project, PROBE)
                width, height = image["size"]
                for layer in image["layers"]:
                    x, y, w, h = layer["bounds"]
                    self.assertTrue(x < width and y < height and x + w > 0 and y + h > 0,
                                    f"{layer['name']} lies outside the canvas at {layer['bounds']}")
