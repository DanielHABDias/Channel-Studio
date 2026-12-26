import unittest
from validate_composition import validate_dimensions

class Dimensions(unittest.TestCase):
    def test_variants(self):
        for w,h in [(1920,1080),(1280,720),(3840,2160)]:
            validate_dimensions(w,h)
            validate_dimensions(h,w)

    def test_invalid(self):
        for w,h in [(0,0),(16,9),(100,100),(-1920,-1080),(1280.0,720)]:
            with self.assertRaises(ValueError):
                validate_dimensions(w,h)
