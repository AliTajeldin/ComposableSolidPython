from abc import ABC, abstractmethod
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
    self._render_cache = 'not-rendered' # can't use None as marker as it is a valid render result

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

  def color(self, cv: Vec3, comp: OpenSCADObject):
    """apply color vector to given comp and return the colored comp.
       color vectors are an rgb tuple where each value is in range [0,255].
    """
    return color((cv[0]/255.0, cv[1]/255.0, cv[2]/255.0))(comp)

  @abstractmethod
  def render(self) -> OpenSCADObject | None:
    """TODO: add render description here"""
    ...

  def _render(self) -> OpenSCADObject | None:
    """use cached render to avoid calling `render` twice when same component
       is placed twice inside parent"""
    if self._render_cache == 'not-rendered':
      self._render_cache = self.render()
    return cast(OpenSCADObject | None, self._render_cache)

  def render_all(self) -> OpenSCADObject:
    """render this component plus render_all of it's children"""
    me_and_children : List[OpenSCADObject | None] = [self._render()] + self._r_children
    me_and_children_filt = filter(None, me_and_children)
    return union()(*me_and_children_filt)

  def place(self,
            comp: Self,
            rel_to: str = 'BL',
            rel_to_comp: List[RelToCompT] | RelToCompT = [],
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
    
    dx = rel_to_offset(rel_to[0], 'LCR', pw, w)
    dy = rel_to_offset(rel_to[1], 'FCB', pl, l)
    dz = rel_to_offset(rel_to[2], 'BCT', ph, h)


    if type(rel_to_comp) == type(()):
      rel_to_comp_list = cast(List[RelToCompT], [rel_to_comp])
    else:
      rel_to_comp_list = cast(List[RelToCompT], rel_to_comp)

    for rtc in rel_to_comp_list:
      (c, r) = rtc
      crp = c._rpos
      crd = c._rdim
      if "L" == r:
        dx = crp[0] - w
      if "AL" == r:
        dx = crp[0]
      if "R" == r:
        dx = crp[0] + crd[0]
      if "AR" == r:
        dx = crp[0] + crd[0] - w
      if "F" == r:
        dy = crp[1] + crd[1]
      if "AF" == r:
        dy = crp[1] + crd[1] - l
      if "B" == r:
        dy = crp[1] - l
      if "AB" == r:
        dy = crp[1]
      if "T" == r:
        dz = crp[2] + crd[2]
      if "AT" == r:
        dz = crp[2] + crd[2] - h
      if "U" == r:
        dz = crp[2] - h
      if "AU" == r:
        dz = crp[2]
   
    comp._rpos = add_offsets((dx,dy,dz), offset)
    comp._rdim = (w,l,h)
    out = translate(comp._rpos)(out)

    self._r_children.append(out)

    return out
