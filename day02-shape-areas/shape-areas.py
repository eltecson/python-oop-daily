# helpers.py holds the advanced stuff. You don't need it to follow this file.
from helpers import typeassert, lazyproperty
import math
from abc import ABCMeta, abstractmethod
from typing import Self
from tabulate import tabulate

@typeassert(name=str)
class Shape(metaclass=ABCMeta):
  _fields = []
  def __init__(self, *args) -> None:
    if len(args) != len(self._fields):
      raise TypeError(f"Expected {len(self._fields)} arguments, got {len(args)}.")
    for name, value in zip(self._fields, args):
      setattr(self, name, value)

  def __add__(self, other: Self | int | float) -> int | float:
    if isinstance(other, Shape):
      return self.area + other.area
    if isinstance(other, (int, float)):
      return self.area + other
    return NotImplemented

  __radd__ = __add__

  @abstractmethod
  def area(self) -> int | float:
    pass

@typeassert(radius=(int, float))
class Circle(Shape):
  def __repr__(self) -> str:
    return f"{type(self).__name__}({self.name}, {self.radius})"

  def values(self) -> list:
    return [
      self.name,
      type(self).__name__,
      f"r = {self.radius}",
      f"{self.area:.2f} cm²"
    ]

  @lazyproperty
  def area(self) -> int | float:
    return math.pi * (self.radius ** 2)

@typeassert(length=(int, float), width=(int, float))
class Rectangle(Shape):
  def __repr__(self) -> str:
    return f"{type(self).__name__}({self.name}, {self.length}, {self.width})"

  def values(self) -> list:
    return [
      self.name,
      type(self).__name__,
      f"{self.length} x {self.width}",
      f"{self.area:.2f} cm²"
    ]

  @lazyproperty
  def area(self) -> int | float:
    return self.length * self.width

def find_largest(shapes: list) -> Shape:
  return max(shapes, key=lambda s: s.area)

def print_report(shapes: list) -> None:
  table = tabulate(
    map(lambda s: s.values(), shapes),
    headers=["Name", "Shape", "Size", "Area"],
    tablefmt="presto",
    colalign=("left", "left", "left", "right")
  )
  print(table)
  print(table.splitlines()[1])
  print(f"Total: {sum(shapes):.2f} cm² | Largest: {find_largest(shapes).name}")

def main() -> None:
  shapes = [
    Circle("Coin", 1.5),
    Rectangle("ID card", 8.6, 5.4),
    Circle("Pizza", 15),
  ]
  print_report(shapes)
  try:
    Shape("Blob")
  except TypeError:
    print("Error: Shape is abstract")

if __name__ == "__main__":
  main()