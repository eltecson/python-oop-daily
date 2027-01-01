# Callback Calculator

### Task:

Write a calculator that reads one command per line until `q`.

### Requirements:

- Each command is an operator and two numbers, such as `+ 7 5`
- Map each operator to a function in a `dict`
- Handle division by zero and unknown input without crashing
- At `q`, report how many succeeded and failed

---

### Input:

```python
commands = ["+ 7 5", "* 2.5 4", "/ 9 0", "? 1 2", "q"]
run_calculator(commands)
```

### Output:

```
7 + 5 = 12
2.5 × 4 = 10
9 ÷ 0 → Error: can't divide by zero
✗ unknown operator: ?
Bye! (2 solved, 2 failed)
```

---

> *Try solving it before checking [my code](./callback-calculator.py)*
