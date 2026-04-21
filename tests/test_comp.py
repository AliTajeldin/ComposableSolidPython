import unittest
from solid2 import * # pyright: ignore
from solid2.core.object_base import OpenSCADObject # pyright: ignore

from csp.comp import Comp, add_offsets


class BasicComp(Comp):
    """a dummy component for testing purposes"""
    def __init__(self, dim: Vec3, render_obj : OpenSCADObject | None = None):
        super().__init__(dim)
        self._render_obj = render_obj

    def render(self):
        return self._render_obj or cube(self.dim)

class NoneComp(Comp):
    """a test component that renders nothing, has no children."""
    def __init__(self, dim: Vec3):
        super().__init__(dim)

    def render(self):
        return None


class TestCompBase(unittest.TestCase):
    def setUp(self):
        self.comp = BasicComp((10, 20, 30))


class TestConstructor(TestCompBase):
    def test_dim_property(self):
        self.assertEqual(self.comp.dim, (10, 20, 30))

    def test_w_property(self):
        self.assertEqual(self.comp.w, 10)

    def test_l_property(self):
        self.assertEqual(self.comp.l, 20)

    def test_h_property(self):
        self.assertEqual(self.comp.h, 30)

    def test_dim_str_3d(self):
        self.assertEqual(self.comp.dim_str_3d, "10x20x30")

    def test_dim_str_2d(self):
        self.assertEqual(self.comp.dim_str_2d, "10x20")

    def test_desc(self):
        self.assertEqual(self.comp.desc, "BasicComp: 10x20x30")

class TestColor(TestCompBase):
    def test_color_applies_rgb_normalized(self):
        c = cube((10, 10, 10))
        colored = self.comp.color((255, 128, 64), c)
        self.assertIsNotNone(colored)


class TestRendering(TestCompBase):
    def test_render_all_without_children(self):
        result = self.comp.render_all()
        self.assertIsNotNone(result)

    def test_render_all_with_children(self):
        child = BasicComp((5, 5, 5))
        self.comp.place(child,)
        res = str(self.comp.render_all())
        self.assertRegex(res, r'\[5, 5, 5\]')

    def test_none_render(self):
        nc = NoneComp((10,11,12))
        res = str(nc.render_all())
        self.assertEqual(res, 'union();')


class TestPlace(unittest.TestCase):
    def setUp(self):
        self.parent = BasicComp((100, 100, 100))
        self.child = BasicComp((50, 50, 50)) # TODO: change dims to be different for diff axis (same below)
        self.other = BasicComp((30, 30, 30))

    def test_place_rel_to_and_comp_are_none(self):
        self.parent.place(self.child)
        self.assertEqual(self.child.rpos, (0,0,0))
    
    def test_place_basic_position_LFB(self):
        self.parent.place(self.child, rel_to='LFB')
        self.assertEqual(self.child.rpos, (0,0,0))

    def test_place_basic_position_LFC(self):
        self.parent.place(self.child, rel_to='LFC')
        self.assertEqual(self.child.rpos, (0,0,25))

    def test_place_basic_position_LFT(self):
        self.parent.place(self.child, rel_to='LFT')
        self.assertEqual(self.child.rpos, (0,0,50))

    def test_place_basic_position_LCB(self):
        self.parent.place(self.child, rel_to='LCB')
        self.assertEqual(self.child.rpos, (0,25,0))

    def test_place_basic_position_LCC(self):
        self.parent.place(self.child, rel_to='LCC')
        self.assertEqual(self.child.rpos, (0,25,25))

    def test_place_basic_position_LCT(self):
        self.parent.place(self.child, rel_to='LCT')
        self.assertEqual(self.child.rpos, (0,25,50))

    def test_place_basic_position_LBB(self):
        self.parent.place(self.child, rel_to='LBB')
        self.assertEqual(self.child.rpos, (0,50,0))

    def test_place_basic_position_LBC(self):
        self.parent.place(self.child, rel_to='LBC')
        self.assertEqual(self.child.rpos, (0,50,25))

    def test_place_basic_position_LBT(self):
        self.parent.place(self.child, rel_to='LBT')
        self.assertEqual(self.child.rpos, (0,50,50))

    def test_place_basic_position_CFB(self):
        self.parent.place(self.child, rel_to='CFB')
        self.assertEqual(self.child.rpos, (25,0,0))

    def test_place_basic_position_CFC(self):
        self.parent.place(self.child, rel_to='CFC')
        self.assertEqual(self.child.rpos, (25,0,25))

    def test_place_basic_position_CFT(self):
        self.parent.place(self.child, rel_to='CFT')
        self.assertEqual(self.child.rpos, (25,0,50))

    def test_place_basic_position_CCB(self):
        self.parent.place(self.child, rel_to='CCB')
        self.assertEqual(self.child.rpos, (25,25,0))

    def test_place_basic_position_CCC(self):
        self.parent.place(self.child, rel_to='CCC')
        self.assertEqual(self.child.rpos, (25,25,25))

    def test_place_basic_position_CCT(self):
        self.parent.place(self.child, rel_to='CCT')
        self.assertEqual(self.child.rpos, (25,25,50))

    def test_place_basic_position_CBB(self):
        self.parent.place(self.child, rel_to='CBB')
        self.assertEqual(self.child.rpos, (25,50,0))

    def test_place_basic_position_CBC(self):
        self.parent.place(self.child, rel_to='CBC')
        self.assertEqual(self.child.rpos, (25,50,25))

    def test_place_basic_position_CBT(self):
        self.parent.place(self.child, rel_to='CBT')
        self.assertEqual(self.child.rpos, (25,50,50))

    def test_place_basic_position_RFB(self):
        self.parent.place(self.child, rel_to='RFB')
        self.assertEqual(self.child.rpos, (50,0,0))

    def test_place_basic_position_RFC(self):
        self.parent.place(self.child, rel_to='RFC')
        self.assertEqual(self.child.rpos, (50,0,25))

    def test_place_basic_position_RFT(self):
        self.parent.place(self.child, rel_to='RFT')
        self.assertEqual(self.child.rpos, (50,0,50))

    def test_place_basic_position_RCB(self):
        self.parent.place(self.child, rel_to='RCB')
        self.assertEqual(self.child.rpos, (50,25,0))

    def test_place_basic_position_RCC(self):
        self.parent.place(self.child, rel_to='RCC')
        self.assertEqual(self.child.rpos, (50,25,25))

    def test_place_basic_position_RCT(self):
        self.parent.place(self.child, rel_to='RCT')
        self.assertEqual(self.child.rpos, (50,25,50))

    def test_place_basic_position_RBB(self):
        self.parent.place(self.child, rel_to='RBB')
        self.assertEqual(self.child.rpos, (50,50,0))

    def test_place_basic_position_RBC(self):
        self.parent.place(self.child, rel_to='RBC')
        self.assertEqual(self.child.rpos, (50,50,25))

    def test_place_basic_position_RBT(self):
        self.parent.place(self.child, rel_to='RBT')
        self.assertEqual(self.child.rpos, (50,50,50))

    def test_invalid_rel_to(self):
        with self.assertRaises(ValueError):
            self.parent.place(self.child, rel_to='R')
        with self.assertRaises(ValueError):
            self.parent.place(self.child, rel_to='RXT')


    # TODO: rotation tests should assert on rendered w,l,h after rotation.
    # TODO: add a single complex test case that does rel_to, rotation, and buch of other things.
    # TODO: remove 'CCC' from all these calls.
    def test_place_rotation_L(self):
        self.parent.place(self.child, rel_to='CCC', rotation='L')

    def test_place_rotation_R(self):
        self.parent.place(self.child, rel_to='CCC', rotation='R')

    def test_place_rotation_YL(self):
        self.parent.place(self.child, rel_to='CCC', rotation='YL')

    def test_place_rotation_YR(self):
        self.parent.place(self.child, rel_to='CCC', rotation='YR')

    def test_place_rotation_F(self):
        self.parent.place(self.child, rel_to='CCC', rotation='F')

    def test_place_rotation_B(self):
        self.parent.place(self.child, rel_to='CCC', rotation='B')

    def test_place_offset(self):
        original_pos = self.child.rpos
        self.parent.place(self.child, rel_to='CCC', offset=(5, 10, 15))
        self.assertIsNotNone(self.child.rpos)
        self.assertNotEqual(original_pos, self.child.rpos)

    def test_place_rel_to_comp_L(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'L'))
        self.assertEqual(self.other.rpos, (-5,35,35))

    def test_place_rel_to_comp_AL(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AL'))
        self.assertEqual(self.other.rpos, (25,35,35))

    def test_place_rel_to_comp_R(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'R'))
        self.assertEqual(self.other.rpos, (75,35,35))

    def test_place_rel_to_comp_AR(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AR'))
        self.assertEqual(self.other.rpos, (45,35,35))

    def test_place_rel_to_comp_F(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'F'))
        self.assertEqual(self.other.rpos, (35,-5,35))

    def test_place_rel_to_comp_AF(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AF'))
        self.assertEqual(self.other.rpos, (35,25,35))

    def test_place_rel_to_comp_B(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'B'))
        self.assertEqual(self.other.rpos, (35,75,35))

    def test_place_rel_to_comp_AB(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AB'))
        self.assertEqual(self.other.rpos, (35,45,35))

    def test_place_rel_to_comp_T(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'T'))
        self.assertEqual(self.other.rpos, (35,35,75))

    def test_place_rel_to_comp_AT(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AT'))
        self.assertEqual(self.other.rpos, (35,35,45))

    def test_place_rel_to_comp_U(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'U'))
        self.assertEqual(self.other.rpos, (35,35,-5))

    def test_place_rel_to_comp_AU(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AU'))
        self.assertEqual(self.other.rpos, (35,35,25))

    def test_rel_to_comp_multi(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=[(self.child, 'L'),(self.child, 'AU')])
        self.assertEqual(self.other.rpos, (-5,35,25))

    def test_place_chained_rotations(self):
        self.parent.place(self.child, rel_to='CCC', rotation='L:R:F')


class TestAddOffsets(unittest.TestCase):
    def test_add_offsets(self):
        result = add_offsets((1, 2, 3), (4, 5, 6))
        self.assertEqual(result, (5, 7, 9))

    def test_add_offsets_zeros(self):
        result = add_offsets((0, 0, 0), (1, 2, 3))
        self.assertEqual(result, (1, 2, 3))

    def test_add_offsets_negatives(self):
        result = add_offsets((-1, -2, -3), (1, 2, 3))
        self.assertEqual(result, (0, 0, 0))


if __name__ == '__main__':
    unittest.main()