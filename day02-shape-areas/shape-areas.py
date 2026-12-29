import math
from abc import ABCMeta, abstractmethod
from tabulate import tabulate
from typing import Self

class Typed:
  def __init__(self, name, expected_type) -> None:
    self.name = name
    self.expected_type = expected_type

  def __get__(self, instance, cls) -> any:
    if instance is None:
      return self
    else:
      return instance.__dict__[self.name]

  def __set__(self, instance, value) -> None:
    if not isinstance(value, self.expected_type):
      raise TypeError(f"Expected {self.expected_type}, got {type(value)}.")
    instance.__dict__[self.name] = value

  def __delete__(self, instance) -> None:
    del instance.__dict__[self.name]

def typeassert(**kwargs) -> function:
  def decorate(cls):
    for name, expected_type in kwargs.items():
      setattr(cls, name, Typed(name, expected_type))
    cls._fields = [*cls._fields, *kwargs]
    return cls
  return decorate

class lazyproperty:
  def __init__(self, func) -> None:
    self.func = func

  def __get__(self, instance, cls) -> any:
    if instance is None:
      return self
    else:
      value = self.func(instance)
      setattr(instance, self.func.__name__, value)
      return value

@typeassert(name=str)
class Shape(metaclass=ABCMeta):
  _fields = []
  def __init__(self, *args) -> None:
    if len(args) != len(self._fields):
      raise TypeError(f"Expected {len(self._fields)} arguments, got {len(args)}.")
    for name, value in zip(self._fields, args):
      setattr(self, name, value)
  
  def __add__(self, other: Self | int | float) -> int | float:
    if isinstance(other, type(self)):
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
  largest = float()
  for idx, shape in enumerate(shapes):
    if idx == 0:
      largest = shape
      continue
    if shape.area > largest.area:
      largest = shape
  return largest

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