# Python Object-Oriented Programming Daily

Daily Python projects I built to practice [Object-Oriented Programming](https://www.geeksforgeeks.org/dsa/introduction-of-object-oriented-programming/). You can use this repo to sharpen your OOP skills.

```mermaid
classDiagram
    class Animal {
        +name: str
        +speak()
    }
    class Dog {
        +speak()
    }
    class Cat {
        +speak()
    }
    Animal <|-- Dog
    Animal <|-- Cat
```

> *Example of OOP (Object-Oriented Programming)*

## Prerequisites

| Prerequisite | What you should be able to do | Needed for |
|---|---|---|
| Python 3 installed | Run a `.py` file from the terminal | All exercises |
| Variables and data types | Use strings, numbers and booleans | Attributes |
| Conditionals and loops | Write `if`, `for` and `while` | Method logic |
| Functions | Pass arguments and return values | Methods |
| Lists and dictionaries | Store and access collections | Objects that hold data |
| Basic error handling | Use `try` and `except` | Validating input |

## How to use this repo

1. Fork/clone this repository.
2. Pick a `day*/` directory (such as [`./day01-money`](./day01-money)).
3. Read its tasks, input, and the output it expects.
> *Try it yourself before opening my code.*
4. Create your own solution directory (such as `./day01-money/solution/`) and put your solution files there.
5. *(optional)* Compare with my code.

## License

This project is licensed under the [MIT License](./LICENSE).
