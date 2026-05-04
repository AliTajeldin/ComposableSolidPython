#!/usr/bin/env python

from operator import itemgetter
from typing import Any, Dict

from solid2 import * # pyright: ignore
from csp import Comp
from csp.helper import rel_points_to_abs

class Holder(Comp):
    # TODO: should take dims of arm, not whole object and multiply by 1.707 ....
    def __init__(self, dim: Vec3 = (0,0,0)):
        pass

class Wall(Comp):
    x : float
    y : int
    def __init__(self, dim: Vec3 = (0,0,0)):
        self.x = 5
        super().__init__(dim)

    def render(self):
        return cube(2,2,2)

DEFAULT_CONFIG = {
    'arm_length' : 40,
    'arm_width' : 20,
    'arm_thickness' : 3,
    'arm_catch_len' : 10,
    'arm_fin_len' : 15,
}

class Arm(Comp):
    def __init__(self, config : Dict[str,Any]):
        self.config = config
        self.conf_getter = itemgetter('arm_length', 'arm_width', 'arm_thickness', 'arm_catch_len', 'arm_fin_len')
        (l,w,t,cl,f) = self.conf_getter(self.config)
        dim = (l + 0.7 * cl + t, w, t + 0.7 * cl + f)
        super().__init__(dim)

    def render(self):
        (l,w,t,cl,f) = self.conf_getter(self.config)

        # --- arm ---
        rel_points = [(0,0),(0,t),(l,0),(0.7*cl,0.7*cl),(t,0),None,(l+t,0)]
        abs_points = rel_points_to_abs(rel_points)
        arm = linear_extrude(height=w)(polygon(abs_points))

        # --- fin ---
        fin = linear_extrude(height=t)(polygon([(0,0), (0,f), (f,0)]))
        fin_pos = [0,0,((w+t)/2)]
        return union()(
            arm,
            fin.rotateX(180).translate(fin_pos)
        )


def main():
    # w = Wall((10, 10, 10))
    # w.render_to_file()
    a = Arm(DEFAULT_CONFIG)
    # a.render()
    print(a.dim)
    a.render_to_file()


if __name__ == "__main__":
    main()
