import unittest
import sphere
import math

class sphereTest(unittest.TestCase):

    #these need to be updated for a sphere
    def test_volume1(self):
        self.assertAlmostEqual(sphere.volume(1), (4/3) * math.pi * 1**3, places=5)

    def test_volume2(self):
        self.assertAlmostEqual(sphere.volume(2), (4/3) * math.pi * 8, places=5)

    def test_volume3(self):
        self.assertAlmostEqual(sphere.volume(5), (4/3) * math.pi * 125, places=5)
    #failing test
    #def test_volume3(self):
        #assert(sphere.volume(10,1000) == ??)


if __name__ == '__main__':
    unittest.main()
