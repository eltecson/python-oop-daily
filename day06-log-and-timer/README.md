# Log & Timer

### Task:

Write two decorators and apply both to `add()` and `greet()`.

### Requirements:

- `@log` prints the call, its arguments and the return value
- `@timer` measures the call in milliseconds
- Use `functools.wraps` so the function keeps its name

---

### Input:

```python
@log
@timer
def add(a, b):
  return a + b

@log
@timer
def greet(name, excited=False):
  return f"Hi, {name}{'!' if excited else '.'}"

add(2, 3)
greet("Ana", excited=True)
print(f"Names kept: {add.__name__}, {greet.__name__}")
```

### Output:

```
▶ add(2, 3)
⏱ add: 0.00 ms
◀ add returned 5
▶ greet('Ana', excited=True)
⏱ greet: 0.00 ms
◀ greet returned 'Hi, Ana!'
Names kept: add, greet
```

---

> *Try solving it before checking [my code](./log-and-timer.py)*
