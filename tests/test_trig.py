try:
    import unittest2 as unittest
except:
    import unittest
from pyrr import trig


class test_trig(unittest.TestCase):
    def test_import(self):
        import pyrr
        pyrr.trig
        from pyrr import trig

    def test_aspec_ratio(self):
        self.assertEqual(trig.aspect_ratio(1920, 1080), 1920./1080.)

    @unittest.skip('Need a test here')
    def test_calculate_fov(self):
        pass

    @unittest.skip('Need a test here')
    def test_calculate_zoom(self):
        pass

    @unittest.skip('Need a test here')
    def test_calculate_height(self):
        pass

    @unittest.skip('Need a test here')
    def test_calculate_plane_size(self):
        pass


def test_pyrr_fov():
    import numpy as np
    from pyrr import trig as m

    np.testing.assert_allclose(m.calculate_height(90., 3.), 6.)
    np.testing.assert_allclose(m.calculate_zoom(90., 6.), 3.)
    np.testing.assert_allclose(m.calculate_plane_size(2., 90., 3.), [12., 6.])


if __name__ == '__main__':
    unittest.main()
