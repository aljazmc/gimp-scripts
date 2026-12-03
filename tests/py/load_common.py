"""scripts/common.py, imported for the test_* files about it, and a
stand-in image. It imports GIMP's introspection bindings (gi with Gimp
3.0), which work without a running GIMP."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
common = importlib.import_module("common")


class FakeImage:
    """Records crop() and scale() like a Gimp.Image."""

    def __init__(self, width, height):
        self.width, self.height = width, height
        self.calls = []

    def get_width(self):
        return self.width

    def get_height(self):
        return self.height

    def crop(self, width, height, x, y):
        self.calls.append(("crop", width, height, x, y))
        self.width, self.height = width, height

    def scale(self, width, height):
        self.calls.append(("scale", width, height))
        self.width, self.height = width, height
