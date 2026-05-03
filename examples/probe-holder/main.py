#!/usr/bin/env python

from typing import Tuple
from solid2 import * # pyright: ignore
from csp import Comp

class Wall(Comp):
    def __init__(self, dim: Tuple[float, float, float]):
        super().__init__(dim)

    def render(self):
        return None

w=Wall((10,10,10))

s=cube(10,10,10)
scad_render_to_file(s, "output.scad")
