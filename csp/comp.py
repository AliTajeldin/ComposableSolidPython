from abc import ABC, abstractmethod
import functools
from typing import List, Self, Tuple, cast
from solid2 import * # pyright: ignore
from solid2.core.object_base import OpenSCADObject # pyright: ignore


type RelToCompT = Tuple["Comp", str]

def add_offsets(o1: Vec3, o2: Vec3) -> Vec3:
  return (o1[0]+o2[0], o1[1]+o2[1], o1[2]+o2[2])


class Comp(ABC):
  """base class of all components that need to be placed in the project"""
  def __init__(self, dim: Vec3):
    self._dim = dim
    self._r_children : List[OpenSCADObject]= [] # rendered children
    self._rpos = (0,0,0) # last rendered position of this comp relative to parent.
    self._rdim = (0,0,0) # dimension of comp when it got rendered.

  @property
  def dim(s): return s._dim

  @property
  def w(s): return s._dim[0]

  @property
  def l(s): return s._dim[1]

  @property
  def h(s): return s._dim[2]

  @property
  def rpos(s): return s._rpos

  @property
  def rdim(s): return s._rdim

  @property
  def dim_str_3d(self) -> str:
    (w,l,h) = self.dim
    return f"{w}x{l}x{h}"

  @property
  def dim_str_2d(self) -> str:
    (w,l,_) = self.dim
    return f"{w}x{l}"

  @property
  def desc(self) -> str:
    """one line description of what this comp is"""
    return type(self).__name__ + ': ' + self.dim_str_3d

  @abstractmethod
  def render(self) -> OpenSCADObject | None:
    """TODO: add render description here"""
    ...

  @functools.cache
  def render_all(self) -> OpenSCADObject:
    """render this component plus render_all of it's children"""
    me_and_children : List[OpenSCADObject | None] = [self.render()] + self._r_children
    me_and_children_filt = filter(None, me_and_children)
    return union()(*me_and_children_filt)

  def place(self,
            comp: Self,
            rel_to: str | None = None,
            rel_to_comp: List[RelToCompT] | RelToCompT | None = None,
            rotation: str ='',
            offset: Vec3 = (0,0,0)):
    """places a child comp inside this comp.
       rel_to: three character designating relative location to x,y,z axis respectively.
            '[LCR][FCB][BCT]' which stand for Left, Center, Right, Front, Back, Bottom and Top.
       rel_to_comp: (rcomp, rel_pos) or [(rcomp, rel_pos), ...] for multiple placements.
                rcomp is the comp we want to position next to.
                rel_pos is one of "LRFBTU" for left, right, front, back, top, under
                if "A" as in "AL" or "AT" then align position to left, top, etc.
       rotation: A sequence of rotation directives to be applied in order:
                L,R to rotate comp 90,-90 around z-axis
                YL|YR to rotate comp left/right 90 degress along y-axis
                F,B to rotate front/back on the x-axis
       offset: (x,y,z) offset to apply to comp after rotation
       Note: the placement takes the w,l,h of child comp when placing.  if child comp is placed on the right side of this comp,
       then the offset is from the right side of the child comp.
    """
    (pw,pl,ph) = self.dim
    (w,l,h) = comp.dim
    out = comp.render_all()

    # print(f"placing {self.dim}, {comp.dim}, {rel_to}, {rel_to_comp}, {rotation}, {offset}")
    for r in rotation.split(':'):
      if r == 'L':
        out = translate((l,0,0))(rotate(90)(out))
        (w,l) = (l,w)
      if r == 'R':
        out = translate((0,w,0))(rotate(-90)(out))
        (w,l) = (l,w)
      if r in ('YL', 'V'):
        out = translate((h,0,0))(rotate((0,-90,0))(out))
        (w,h) = (h,w)
      if r == 'YR':
        out = translate((0,0,w))(rotate((0,90,0))(out))
        (w,h) = (h,w)
      if r == 'F':
        out = up(l)(rotate((-90,0,0))(out))
        (l,h) = (h,l)
      if r == 'B':
        out = forward(h)(rotate((90,0,0))(out))
        (l,h) = (h,l)

    def rel_to_offset(pos: str, opt: str, pv: float, cv:float) -> float:
      """compute offset based on `pos` character.  `pos` must be one of possible option characters in `opt`.
         `opt` must be 3 characters.  First means shift least, middle is for center, and right char is for furthest away to parent edge.
         For exampe, x-axis would use 'LCR' to designate the three options for left/center/right, whereas
         y-axis would use 'BCT' for bottom, center, right.
         pv, cv are the parent and component to place dimensions in current axis.
      """
      if pos not in opt:
        raise ValueError(f"invalid pos parameter {pos} for opt {opt}")
      if len(opt) != 3:
        raise ValueError(f"opt {opt} must be 3 characters long")
      
      if pos == opt[1]:
        return (pv-cv)/2
      if pos == opt[2]:
        return pv - cv
      return 0

    (dx,dy,dz) = (0,0,0)
    if rel_to:
      if len(rel_to) != 3: raise ValueError("rel_to must be 3 characters")
      dx = rel_to_offset(rel_to[0], 'LCR', pw, w)
      dy = rel_to_offset(rel_to[1], 'FCB', pl, l)
      dz = rel_to_offset(rel_to[2], 'BCT', ph, h)

    if rel_to_comp is None:
      rel_to_comp = []
    if type(rel_to_comp) == type(()):
      rel_to_comp_list = cast(List[RelToCompT], [rel_to_comp])
    else:
      rel_to_comp_list = cast(List[RelToCompT], rel_to_comp)

    for rtc in rel_to_comp_list:
      (c, r) = rtc
      ref_c_rpos = c._rpos
      ref_c_rdim = c._rdim
      if "L" == r:
        dx = ref_c_rpos[0] - w
      if "AL" == r:
        dx = ref_c_rpos[0]
      if "R" == r:
        dx = ref_c_rpos[0] + ref_c_rdim[0]
      if "AR" == r:
        dx = ref_c_rpos[0] + ref_c_rdim[0] - w
      if "F" == r:
        dy = ref_c_rpos[1] - l
      if "AF" == r:
        dy = ref_c_rpos[1]
      if "B" == r:
        dy = ref_c_rpos[1] + ref_c_rdim[1]
      if "AB" == r:
        dy = ref_c_rpos[1] + ref_c_rdim[1] - l
      if "T" == r:
        dz = ref_c_rpos[2] + ref_c_rdim[2]
      if "AT" == r:
        dz = ref_c_rpos[2] + ref_c_rdim[2] - h
      if "U" == r:
        dz = ref_c_rpos[2] - h
      if "AU" == r:
        dz = ref_c_rpos[2]
   
    comp._rpos = add_offsets((dx,dy,dz), offset)
    comp._rdim = (w,l,h)
    out = translate(comp._rpos)(out)

    self._r_children.append(out)

    return out

  def compute_children_bbox(self) -> tuple[Vec3, Vec3]:
    """compute bounding box of all placed children. returns (min_pos, max_pos)."""
    if not self._r_children:
      return ((0,0,0), (0,0,0))
    
    # collect all child comp objects that were placed (they have _rpos and _rdim)
    mins = [float('inf'), float('inf'), float('inf')]
    maxs = [float('-inf'), float('-inf'), float('-inf')]
    
    for child in self._r_children:
      # find the corresponding comp object by looking through attributes
      pass
    
    # iterate through all attributes to find child comps with _rpos/_rdim
    for attr_name in dir(self):
      attr = getattr(self, attr_name)
      if isinstance(attr, Comp) and hasattr(attr, '_rpos') and hasattr(attr, '_rdim'):
        pos = attr._rpos
        dim = attr._rdim
        for i in range(3):
          mins[i] = min(mins[i], pos[i])
          maxs[i] = max(maxs[i], pos[i] + dim[i])
    
    return (tuple(mins), tuple(maxs))

  def render_to_file(self, filename: str = 'output.scad'):
    r = self.render_all()
    scad_render_to_file(r, filename)
    
  # --------- Helper methods ------------

  def color(self, cv: Vec3, comp: OpenSCADObject):
    """apply color vector to openscad rendered object.
       color vectors are an rgb tuple where each value is in range [0,255].
    """
    return color((cv[0]/255.0, cv[1]/255.0, cv[2]/255.0))(comp)

  # TODO: implement these funcs.
  def fill_w_sphere(self):
    ...
  def fill_w_cylinder(self):
    ...

