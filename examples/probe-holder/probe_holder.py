#!/usr/bin/env python

from operator import itemgetter
from typing import Any, Dict

from solid2 import * # pyright: ignore
from csp import Comp
from csp.helper import rel_points_to_abs

DEFAULT_CONFIG = {
    'wall_height' : 15,
    'wall_depth' : 3,
    'hole_diam': 3,
    'hole_sink_diam' : 5,
    'num_holes' : 2,
    'num_slots' : 8,
    'slot_spacing' : 12.7,
    'arm_length' : 40,
    'arm_width' : 15,
    'arm_thickness' : 3,
    'arm_catch_len' : 10,
    'arm_fin_len' : 15,
}

class Holder(Comp):
    def __init__(self, config: Dict[str,Any] = {}):
        self.config = DEFAULT_CONFIG | config
        for key in DEFAULT_CONFIG:
            setattr(self, key, self.config.get(key))
        self.arm = Arm(self.config)
        self.num_arms = self.num_slots+1
        self.wall_len = self.num_arms * self.arm_width + self.num_slots * self.slot_spacing
        dim = (self.wall_depth + self.arm.dim[0], self.wall_len, self.wall_height + self.arm.dim[2])
        super().__init__(dim)
        print(f"holder dim = {dim}")

    def render(self):
        wall = Wall((self.wall_depth, self.wall_len, self.dim[2]))
        self.place(wall)

        for i in range(self.num_arms):
            y = i * (self.arm_width + self.slot_spacing)
            self.place(self.arm, rel_to_comp=(wall, 'R'), offset=(0,y,0))

        return None
    

class Wall(Comp):
    # TODO: add holes here
    def __init__(self, dim: Vec3):
        super().__init__(dim)

    def render(self):
        return cube(self.dim)

class Arm(Comp):
    def __init__(self, config : Dict[str,Any]):
        self.config = config
        self.conf_getter = itemgetter('arm_length', 'arm_width', 'arm_thickness', 'arm_catch_len', 'arm_fin_len')
        (l,w,t,cl,f) = self.conf_getter(self.config)
        dim = (l + 0.7 * cl + t, w, t + 0.7 * cl + f)
        print(f"arm dim = {dim}")
        super().__init__(dim)

    def render(self):
        (l,w,t,cl,f) = self.conf_getter(self.config)

        # --- arm ---
        rel_points = [(0,0),(0,t),(l,0),(0.7*cl,0.7*cl),(t,0),None,(l+t,0)]
        abs_points = rel_points_to_abs(rel_points)
        arm = forward(w)(rotate((90,0,0))(linear_extrude(height=w)(polygon(abs_points))))

        # --- fin ---
        fin = linear_extrude(height=t)(polygon([(0,0), (0,f), (l,0)]))
        fin_pos = [0,((w-t)/2),0]
        return translateZ(f)(union()(
            arm,
            fin.rotateX(-90).translate(fin_pos)
            # fin.rotateX(-90)
        ))


def main():
    h = Holder()
    h.render_to_file()
    # w = Wall((10, 10, 10))
    # w.render_to_file()
    # a = Arm(DEFAULT_CONFIG)
    # a.render()
    # print(a.dim)
    # a.render_to_file()


if __name__ == "__main__":
    main()
