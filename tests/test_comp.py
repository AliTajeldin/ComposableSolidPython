import unittest
from solid2 import * # pyright: ignore
from solid2.core.object_base import OpenSCADObject # pyright: ignore

from csp.comp import Comp, add_offsets


class TestComp(Comp):
    def __init__(self, dim: Vec3, render_obj : OpenSCADObject | None = None):
        super().__init__(dim)
        self._render_obj = render_obj

    def render(self):
        return self._render_obj or cube(self.dim)


class TestCompBase(unittest.TestCase):
    def setUp(self):
        self.comp = TestComp((10, 20, 30))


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
        self.assertEqual(self.comp.desc, "TestComp: 10x20x30")


class TestColor(TestCompBase):
    def test_color_applies_rgb_normalized(self):
        c = cube((10, 10, 10))
        colored = self.comp.color((255, 128, 64), c)
        self.assertIsNotNone(colored)


class TestRendering(TestCompBase):
    def test_render_caching(self):
        self.comp._render()
        first_result = self.comp._render_cache
        second_result = self.comp._render()
        self.assertEqual(first_result, second_result)

    def test_render_all_without_children(self):
        result = self.comp.render_all()
        self.assertIsNotNone(result)

    def test_render_all_with_children(self):
        child = TestComp((5, 5, 5))
        self.comp.place(child, rel_to='LFB')
        result = self.comp.render_all()
        self.assertIsNotNone(result)

class TestPlace(unittest.TestCase):
    def setUp(self):
        self.parent = TestComp((100, 100, 100))
        self.child = TestComp((50, 50, 50))

    def test_place_basic_position_LFB(self):
        self.parent.place(self.child, rel_to='LFB')
        self.assertIsNotNone(self.child.rpos)
        print(self.child.rpos)

    def test_place_basic_position_LFC(self):
        self.parent.place(self.child, rel_to='LFC')
        self.assertIsNotNone(self.child.rpos)
        print(self.child.rpos)

    def test_place_basic_position_LFT(self):
        self.parent.place(self.child, rel_to='LFT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_LCB(self):
        self.parent.place(self.child, rel_to='LCB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_LCC(self):
        self.parent.place(self.child, rel_to='LCC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_LCT(self):
        self.parent.place(self.child, rel_to='LCT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_LBB(self):
        self.parent.place(self.child, rel_to='LBB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_LBC(self):
        self.parent.place(self.child, rel_to='LBC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_LBT(self):
        self.parent.place(self.child, rel_to='LBT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CFB(self):
        self.parent.place(self.child, rel_to='CFB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CFC(self):
        self.parent.place(self.child, rel_to='CFC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CFT(self):
        self.parent.place(self.child, rel_to='CFT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CCB(self):
        self.parent.place(self.child, rel_to='CCB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CCC(self):
        self.parent.place(self.child, rel_to='CCC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CCT(self):
        self.parent.place(self.child, rel_to='CCT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CBB(self):
        self.parent.place(self.child, rel_to='CBB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CBC(self):
        self.parent.place(self.child, rel_to='CBC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_CBT(self):
        self.parent.place(self.child, rel_to='CBT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RFB(self):
        self.parent.place(self.child, rel_to='RFB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RFC(self):
        self.parent.place(self.child, rel_to='RFC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RFT(self):
        self.parent.place(self.child, rel_to='RFT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RCB(self):
        self.parent.place(self.child, rel_to='RCB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RCC(self):
        self.parent.place(self.child, rel_to='RCC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RCT(self):
        self.parent.place(self.child, rel_to='RCT')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RBB(self):
        self.parent.place(self.child, rel_to='RBB')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RBC(self):
        self.parent.place(self.child, rel_to='RBC')
        self.assertIsNotNone(self.child.rpos)

    def test_place_basic_position_RBT(self):
        self.parent.place(self.child, rel_to='RBT')
        self.assertIsNotNone(self.child.rpos)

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
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'L'))

    def test_place_rel_to_comp_R(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'R'))

    def test_place_rel_to_comp_F(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'F'))

    def test_place_rel_to_comp_B(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'B'))

    def test_place_rel_to_comp_T(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'T'))

    def test_place_rel_to_comp_U(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'U'))

    def test_place_rel_to_comp_AL(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'AL'))

    def test_place_rel_to_comp_AR(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'AR'))

    def test_place_rel_to_comp_AF(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'AF'))

    def test_place_rel_to_comp_AB(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'AB'))

    def test_place_rel_to_comp_AT(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'AT'))

    def test_place_rel_to_comp_AU(self):
        ref = TestComp((30, 30, 30))
        self.parent.place(ref, rel_to='CCC')
        self.parent.place(self.child, rel_to='CCC', rel_to_comp=(ref, 'AU'))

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