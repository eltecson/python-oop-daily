# Money Class

## Task

Money class: amount + currency, validated property, +, str and repr. Map PHP to ₱.

---

## Input

```bash
a = Money(1250, "PHP")
b = Money(250.5, "PHP")
print(a)
print(f"{a} + {b} = {a + b}")
print(repr(b))
Money(-5, "PHP")
```

## Output

```bash
₱1,250.00
₱1,250.00 + ₱250.50 = ₱1,500.50
Money(amount=250.50, currency='PHP')
ValueError: amount can't be negative: -5
```
