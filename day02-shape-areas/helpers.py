from typing import Any, Callable

# This goes way past what the task asks. You're not expected to know it yet.
class Typed:
  def __init__(self, name: str, expected_type: type) -> None:
    self.name = name
    self.expected_type = expected_type

  def __get__(self, instance: object, cls: type) -> Any:
    if instance is None:
      return self
    else:
      return instance.__dict__[self.name]

  def __set__(self, instance: object, value: Any) -> None:
    if not isinstance(value, self.expected_type):
      raise TypeError(f"Expected {self.expected_type}, got {type(value)}.")
    instance.__dict__[self.name] = value
    # Fix stale area
    for key in list(instance.__dict__):
      if key.startswith("_lazy_"):
        del instance.__dict__[key]

  def __delete__(self, instance: object) -> None:
    del instance.__dict__[self.name]

def typeassert(**kwargs) -> Callable:
  def decorate(cls: type) -> type:
    for name, expected_type in kwargs.items():
      setattr(cls, name, Typed(name, expected_type))
    cls._fields = [*cls._fields, *kwargs]
    return cls
  return decorate

def lazyproperty(func: Callable) -> property:
  name = "_lazy_" + func.__name__
  @property
  def lazy(self) -> Any:
    if hasattr(self, name):
      return getattr(self, name)
    else:
      value = func(self)
      setattr(self, name, value)
      return value
  return lazy