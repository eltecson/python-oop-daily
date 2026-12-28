# Money Class

### Task:

Write a `Money` class that stores an amount and a currency code.

### Requirements:

- Make `amount` a property that rejects negative numbers with `ValueError`
- Adding two `Money` objects returns a new one; refuse different currencies
- `__str__` shows the `₱` symbol, commas and 2 decimals
- `__repr__` shows the class name and both fields

---

### Input:

```python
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
```

### Output:

```python
₱1,250.00
₱1,250.00 + ₱250.50 = ₱1,500.50
Money(amount=250.50, currency='PHP')
Error: amount can't be negative: -5
Error: can't add PHP and USD
```

---

> *Try solving it before checking [my code](./money.py)*
