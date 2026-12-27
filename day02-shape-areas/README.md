# Shape Areas

### Task:

Write an abstract class `Shape` with an abstract `area()` method.

### Requirements:

- `Circle` and `Rectangle` inherit from it, each with a name
- Store both in one list and loop without checking their type
- Print one aligned row per shape (name, kind, size, area), then the total

---

### Input:

```python
shapes = [
  Circle("Coin", 1.5),
  Rectangle("ID card", 8.6, 5.4),
  Circle("Pizza", 15),
]
print_report(shapes)
try:
  Shape("Blob")
except TypeError:
  print("Error: Shape is abstract")  shapes = [
    Circle("Coin", 1.5),
    Rectangle("ID card", 8.6, 5.4),
    Circle("Pizza", 15),
]
print_report(shapes)
try:
    Shape("Blob")
except TypeError:
    print("Error: Shape is abstract")
```

### Output:

```python
Name    | Shape     | Size      |       Area
--------+-----------+-----------+-----------
Coin    | Circle    | r = 1.5   |   7.07 cm²
ID card | Rectangle | 8.6 × 5.4 |  46.44 cm²
Pizza   | Circle    | r = 15    | 706.86 cm²
--------+-----------+-----------+-----------
Total: 760.37 cm² | Largest: Pizza
Error: Shape is abstract
```

---

> *Try solving it before checking [my code](./shape-areas.py)*
