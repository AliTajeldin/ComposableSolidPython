from typing import Sequence

from solid2 import * # pyright: ignore

def rel_points_to_abs(points: Sequence[P2 | None]) -> Sequence[P2]:
    """convert sequence of points to sequence of absolute point coordinates.
    if None is passed as a point, next point is considered absolute position."""

    cur_pos : P2 = (0,0)
    abs_points : Sequence[P2] = []
    for p in points:
        if p is None:
            cur_pos = (0,0)
        else:
            cur_pos = (cur_pos[0]+p[0],cur_pos[1]+p[1])
            abs_points.append(cur_pos)
    return abs_points
