from babel.numbers import format_currency

class Money:
  def __init__(self, amount, currency):
    if amount < 0:
      raise ValueError(f"amount can't be negative: {amount}")
    self.amount = amount
    self.currency = currency.upper()

  def __str__(self):
    return format_currency(self.amount, self.currency)
  
  def __repr__(self):
    return f"Money(amount={self.amount}, currency='{self.currency}')"
  
  def __add__(self, other):
    isNumber = isinstance(other, (int, float))
    if self.currency == other.currency:
      return Money(self.amount + other if isNumber else other.amount , self.currency)
    raise ValueError(f"currency mismatch: cannot add {self.currency} to {other.currency}.")
  
  def __sub__(self, other):
    isNumber = isinstance(other, (int, float))
    if self.currency == other.currency:
      return Money(self.amount - other if isNumber else other.amount, self.currency)
    raise ValueError(f"currency mismatch: cannot subtract {self.currency} to {other.currency}.")

  def __truediv__(self, other):
    isNumber = isinstance(other, (int, float))
    if self.currency == other.currency:
      return Money(self.amount / other if isNumber else other.amount, self.currency)
    raise ValueError(f"currency mismatch: cannot divide {self.currency} to {other.currency}.")

  def __mul__(self, other):
    isNumber = isinstance(other, (int, float))
    if self.currency == other.currency:
      return Money(self.amount * other if isNumber else other.amount, self.currency)
    raise ValueError(f"currency mismatch: subtractultiply {self.currency} to {other.currency}.")

  __rmul__ = __mul__

def main() -> None:
  a = Money(1250, "PHP")
  b = Money(250.5, "PHP")
  print(a)
  print(f"{a} + {b} = {a + b}")
  print(f"{a} - {b} = {a - b}")
  print(f"{a} / {b} = {a / b}")
  print(f"{a} * {b} = {a * b}")
  print(repr(b))
  Money(-5, "PHP")

if __name__ == "__main__":
  main()