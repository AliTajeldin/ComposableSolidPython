from typing import Tuple, cast
from solid2 import * # pyright: ignore

def inch_to_mm(inches: float) -> float:
    """Convert inches to millimeters."""
    return inches * 25.4

def inch_to_mm3(inches: Vec3) -> Tuple[float, float, float]:
    """Convert a 3D vector in inches to millimeters."""
    return cast(Vec3, tuple(inch_to_mm(i) for i in inches))
