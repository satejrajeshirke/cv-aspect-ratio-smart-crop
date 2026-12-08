import unittest
from smart_crop.mod import center_crop_box
class T(unittest.TestCase):
    def test_c(self): self.assertEqual(center_crop_box(100, 100, 50, 50), (25, 25, 75, 75))
