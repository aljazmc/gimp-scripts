"""square() of scripts/common.py crops the center of a landscape or portrait
image to a square and scales it, on a stand-in image.

Run: python3 -m unittest discover tests/py -p test_square_crops_the_center_and_scales.py
"""
import unittest

from load_common import FakeImage, common


class SquareCropsTheCenterAndScalesTest(unittest.TestCase):

    def test_square_crops_the_center_and_scales(self):
        cases = {
            "landscape": ((1920, 1080), ("crop", 1080, 1080, 420, 0)),
            "portrait": ((600, 1000), ("crop", 600, 600, 0, 200)),
        }
        for case, (size, crop) in cases.items():
            with self.subTest(case):
                image = FakeImage(*size)
                common.square(image, 256)
                self.assertEqual(image.calls, [crop, ("scale", 256, 256)])
