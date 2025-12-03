import unittest
import sphere
import math

class sphereTest(unittest.TestCase):

    #these need to be updated for a sphere
    def test_volume1(self):
        expected = (4.0 / 3.0) * math.pi * (1 ** 3)
        self.assertAlmostEqual(sphere.volume(1), expected, places = 5)

    def test_volume2(self):
        expected = 0.0
        self.assertEqual(sphere.volume(0), expected)

    def test_volume3(self):
        expected = (4.0/3.0) * math.pi * (3 ** 3)
        self.assertAlmostEqual(sphere.volume(3), expected, places = 5)

    #failing test
    #def test_volume3(self):
        #assert(sphere.volume(10,1000) == ??)


if __name__ == '__main__':
    unittest.main()
