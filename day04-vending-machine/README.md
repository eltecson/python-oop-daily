# Vending Machine

### Task:

Simulate a vending machine with the states `IDLE`, `PAYING` and `DISPENSING`.

### Requirements:

- `pick` chooses an item; `insert` adds money
- Show how much is still needed, or the change
- Lower the stock after a sale and return to `IDLE`
- Raise `RuntimeError` for actions that don't fit the current state

---

### Input:

```python
vm = VendingMachine({"Cola": (25, 5)})
actions = [("insert", 10), ("pick", "Cola"), ("insert", 10), ("insert", 20)]
for action, value in actions:
  try:
    getattr(vm, action)(value)
  except RuntimeError as err:
    print(f"✗ {err}")
print(f"[{vm.state}] Cola left: {vm.stock('Cola')}/5")
```

### Output:

```
✗ can't insert money while IDLE
[PAYING] Cola: ₱25.00
[PAYING] ₱10.00 in | ₱15.00 to go
[DISPENSING] Cola → change: ₱5.00
[IDLE] Cola left: 4/5
```

---

> *Try solving it before checking [my code](./vending-machine.py)*
