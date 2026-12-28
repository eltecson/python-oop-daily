from typing import Self
from babel.numbers import format_currency

class Money:
  def __init__(self, amount: int | float, currency: str) -> None:
    if amount < 0:
      raise ValueError(f"amount can't be negative: {amount}")
    self.amount = float(amount)
    self.currency = currency.upper()

  def __str__(self) -> str:
    return format_currency(self.amount, self.currency)
  
  def __repr__(self) -> str:
    return f"Money(amount={self.amount}, currency='{self.currency}')"

  def __add__(self, other: Self | int | float) -> Self:
    if not isinstance(other, (type(self), int, float)):
      return NotImplemented
    isNumber = isinstance(other, (int, float))
    if isNumber or self.currency == other.currency:
      return type(self)(self.amount + (other if isNumber else other.amount) , self.currency)
    raise ValueError(f"cannot add {self.currency} and {other.currency}.")
  
  def __sub__(self, other: Self | int | float) -> Self:
    if not isinstance(other, (type(self), int, float)):
      return NotImplemented
    isNumber = isinstance(other, (int, float))
    if isNumber or self.currency == other.currency:
      return type(self)(self.amount - (other if isNumber else other.amount), self.currency)
    raise ValueError(f"cannot subtract {self.currency} and {other.currency}.")

  def __truediv__(self, other: Self | int | float) -> Self:
    if not isinstance(other, (type(self), int, float)):
      return NotImplemented
    isNumber = isinstance(other, (int, float))
    if isNumber or self.currency == other.currency:
      return type(self)(self.amount / (other if isNumber else other.amount), self.currency)
    raise ValueError(f"cannot divide {self.currency} and {other.currency}.")

  def __mul__(self, other: Self | int | float) -> Self:
    if not isinstance(other, (type(self), int, float)):
      return NotImplemented
    isNumber = isinstance(other, (int, float))
    if isNumber or self.currency == other.currency:
      return type(self)(self.amount * (other if isNumber else other.amount), self.currency)
    raise ValueError(f"cannot multiply {self.currency} and {other.currency}.")

  __rmul__ = __mul__

def main() -> None:
  a = Money(1250, "PHP")
  b = Money(250.5, "PHP")
  print(a)
  print(f"{a} + {b} = {a + b}")
  print(repr(b))
  for amount, code in [(-5, "PHP"), (10, "USD")]:
    try:
      print(a + Money(amount, code))
    except ValueError as err:
      print(f"Error: {err}")

if __name__ == "__main__":
  main()