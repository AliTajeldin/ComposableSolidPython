import unittest
from unittest.mock import patch, MagicMock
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
        self.child = BasicComp((40, 50, 60)) # TODO: change dims to be different for diff axis (same below)
        self.other = BasicComp((15, 20, 25))

    def test_place_rel_to_and_comp_are_none(self):
        self.parent.place(self.child)
        self.assertEqual(self.child.rpos, (0,0,0))
    
    def test_place_rel_to_LFB(self):
        self.parent.place(self.child, rel_to='LFB')
        self.assertEqual(self.child.rpos, (0,0,0))

    def test_place_rel_to_LFC(self):
        self.parent.place(self.child, rel_to='LFC')
        self.assertEqual(self.child.rpos, (0,0,20))

    def test_place_rel_to_LFT(self):
        self.parent.place(self.child, rel_to='LFT')
        self.assertEqual(self.child.rpos, (0,0,40))

    def test_place_rel_to_LCB(self):
        self.parent.place(self.child, rel_to='LCB')
        self.assertEqual(self.child.rpos, (0,25,0))

    def test_place_rel_to_LCC(self):
        self.parent.place(self.child, rel_to='LCC')
        self.assertEqual(self.child.rpos, (0,25,20))

    def test_place_rel_to_LCT(self):
        self.parent.place(self.child, rel_to='LCT')
        self.assertEqual(self.child.rpos, (0,25,40))

    def test_place_rel_to_LBB(self):
        self.parent.place(self.child, rel_to='LBB')
        self.assertEqual(self.child.rpos, (0,50,0))

    def test_place_rel_to_LBC(self):
        self.parent.place(self.child, rel_to='LBC')
        self.assertEqual(self.child.rpos, (0,50,20))

    def test_place_rel_to_LBT(self):
        self.parent.place(self.child, rel_to='LBT')
        self.assertEqual(self.child.rpos, (0,50,40))

    def test_place_rel_to_CFB(self):
        self.parent.place(self.child, rel_to='CFB')
        self.assertEqual(self.child.rpos, (30,0,0))

    def test_place_rel_to_CFC(self):
        self.parent.place(self.child, rel_to='CFC')
        self.assertEqual(self.child.rpos, (30,0,20))

    def test_place_rel_to_CFT(self):
        self.parent.place(self.child, rel_to='CFT')
        self.assertEqual(self.child.rpos, (30,0,40))

    def test_place_rel_to_CCB(self):
        self.parent.place(self.child, rel_to='CCB')
        self.assertEqual(self.child.rpos, (30,25,0))

    def test_place_rel_to_CCC(self):
        self.parent.place(self.child, rel_to='CCC')
        self.assertEqual(self.child.rpos, (30,25,20))

    def test_place_rel_to_CCT(self):
        self.parent.place(self.child, rel_to='CCT')
        self.assertEqual(self.child.rpos, (30,25,40))

    def test_place_rel_to_CBB(self):
        self.parent.place(self.child, rel_to='CBB')
        self.assertEqual(self.child.rpos, (30,50,0))

    def test_place_rel_to_CBC(self):
        self.parent.place(self.child, rel_to='CBC')
        self.assertEqual(self.child.rpos, (30,50,20))

    def test_place_rel_to_CBT(self):
        self.parent.place(self.child, rel_to='CBT')
        self.assertEqual(self.child.rpos, (30,50,40))

    def test_place_rel_to_RFB(self):
        self.parent.place(self.child, rel_to='RFB')
        self.assertEqual(self.child.rpos, (60,0,0))

    def test_place_rel_to_RFC(self):
        self.parent.place(self.child, rel_to='RFC')
        self.assertEqual(self.child.rpos, (60,0,20))

    def test_place_rel_to_RFT(self):
        self.parent.place(self.child, rel_to='RFT')
        self.assertEqual(self.child.rpos, (60,0,40))

    def test_place_rel_to_RCB(self):
        self.parent.place(self.child, rel_to='RCB')
        self.assertEqual(self.child.rpos, (60,25,0))

    def test_place_rel_to_RCC(self):
        self.parent.place(self.child, rel_to='RCC')
        self.assertEqual(self.child.rpos, (60,25,20))

    def test_place_rel_to_RCT(self):
        self.parent.place(self.child, rel_to='RCT')
        self.assertEqual(self.child.rpos, (60,25,40))

    def test_place_rel_to_RBB(self):
        self.parent.place(self.child, rel_to='RBB')
        self.assertEqual(self.child.rpos, (60,50,0))

    def test_place_rel_to_RBC(self):
        self.parent.place(self.child, rel_to='RBC')
        self.assertEqual(self.child.rpos, (60,50,20))

    def test_place_rel_to_RBT(self):
        self.parent.place(self.child, rel_to='RBT')
        self.assertEqual(self.child.rpos, (60,50,40))

    def test_invalid_rel_to(self):
        with self.assertRaises(ValueError):
            self.parent.place(self.child, rel_to='R')
        with self.assertRaises(ValueError):
            self.parent.place(self.child, rel_to='RXT')


    def test_place_rotation_L(self):
        self.parent.place(self.child, rotation='L')
        self.assertEqual(self.child.rpos, (0,0,0))
        self.assertEqual(self.child.rdim, (50,40,60))

    def test_place_rotation_R(self):
        self.parent.place(self.child, rotation='R')
        self.assertEqual(self.child.rpos, (0,0,0))
        self.assertEqual(self.child.rdim, (50,40,60))

    def test_place_rotation_YL(self):
        self.parent.place(self.child, rotation='YL')
        self.assertEqual(self.child.rpos, (0,0,0))
        self.assertEqual(self.child.rdim, (60,50,40))

    def test_place_rotation_YR(self):
        self.parent.place(self.child, rotation='YR')
        self.assertEqual(self.child.rpos, (0,0,0))
        self.assertEqual(self.child.rdim, (60,50,40))

    def test_place_rotation_F(self):
        self.parent.place(self.child, rotation='F')
        self.assertEqual(self.child.rpos, (0,0,0))
        self.assertEqual(self.child.rdim, (40,60,50))

    def test_place_rotation_B(self):
        self.parent.place(self.child, rotation='B')
        self.assertEqual(self.child.rpos, (0,0,0))
        self.assertEqual(self.child.rdim, (40,60,50))


    def test_place_offset(self):
        self.parent.place(self.child, rel_to='CCC', offset=(10,20,30))
        self.assertEqual(self.child.rpos, (40,45,50))

    def test_place_rel_to_comp_L(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'L'))
        self.assertEqual(self.other.rpos, (15,40,37.5))

    def test_place_rel_to_comp_AL(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AL'))
        self.assertEqual(self.other.rpos, (30,40,37.5))

    def test_place_rel_to_comp_R(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'R'))
        self.assertEqual(self.other.rpos, (70,40,37.5))

    def test_place_rel_to_comp_AR(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AR'))
        self.assertEqual(self.other.rpos, (55,40,37.5))

    def test_place_rel_to_comp_F(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'F'))
        self.assertEqual(self.other.rpos, (42.5,5,37.5))

    def test_place_rel_to_comp_AF(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AF'))
        self.assertEqual(self.other.rpos, (42.5,25,37.5))

    def test_place_rel_to_comp_B(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'B'))
        self.assertEqual(self.other.rpos, (42.5,75,37.5))

    def test_place_rel_to_comp_AB(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AB'))
        self.assertEqual(self.other.rpos, (42.5,55,37.5))

    def test_place_rel_to_comp_T(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'T'))
        self.assertEqual(self.other.rpos, (42.5,40,80))

    def test_place_rel_to_comp_AT(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AT'))
        self.assertEqual(self.other.rpos, (42.5,40,55))

    def test_place_rel_to_comp_U(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'U'))
        self.assertEqual(self.other.rpos, (42.5,40,-5))

    def test_place_rel_to_comp_AU(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=(self.child, 'AU'))
        self.assertEqual(self.other.rpos, (42.5,40,20))

    def test_rel_to_comp_multi(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='CCC', rel_to_comp=[(self.child, 'L'),(self.child, 'AU')])
        self.assertEqual(self.other.rpos, (15,40,20))

    def test_place_chained_rotations(self):
        self.parent.place(self.child, rel_to='CCC', rotation='L:R:F')

    def test_place_complex(self):
        self.parent.place(self.child, rel_to='CCC')
        self.parent.place(self.other, rel_to='LBC', rel_to_comp=(self.child, 'AU'), offset=(0,5,0), rotation='YR')
        self.assertEqual(self.other.rpos, (0,85,20))
        self.assertEqual(self.other.rdim, (25,20,15))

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


class TestRenderToFile(TestCompBase):
    @patch('csp.comp.scad_render_to_file')
    def test_render_to_file_passes_filename(self, mock_render):
        self.comp.render_to_file('my_file.scad')
        args = mock_render.call_args[0]
        self.assertEqual(args[1], 'my_file.scad')

    @patch('csp.comp.scad_render_to_file')
    def test_render_to_file_with_default_filename(self, mock_render):
        self.comp.render_to_file()
        args = mock_render.call_args[0]
        self.assertEqual(args[1], 'output.scad')

    @patch('csp.comp.scad_render_to_file')
    def test_render_to_file_passes_rendered_object(self, mock_render):
        self.comp.render_to_file('test.scad')
        args = mock_render.call_args[0]
        render_text = "".join(str(args[0]).split())
        self.assertIsNotNone(args[0])
        self.assertEqual(render_text, "union(){cube(size=[10,20,30]);}")


if __name__ == '__main__':
    unittest.main()
