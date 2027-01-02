def run_calculator(commands: list, *, index: int = 0, inScores: tuple = (0, 0)) -> None:
  SENTINEL_VALUE = "q"
  operators = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
    "/": lambda x, y: x / y,
    # Why not add more
    "**": lambda x, y: x ** y,
    "%": lambda x, y: x % y,
  }

  def safe_error(msg: str) -> None:
    print(f"→ Error: {msg}")

  def to_num(s: str) -> int | float:
    try:
      return int(s)
    except ValueError:
      return float(s)

  def is_decimal(num: int | float) -> bool:
    return bool(num % 1)

  def float_resolver(num: int | float) -> str:
    return f"{num:.2f}" if is_decimal(num) else f"{num:.0f}"

  solved, failed = inScores
  if commands[index] == SENTINEL_VALUE:
    print(f"Bye! ({solved} solved, {failed} failed)")
    return
  
  operand, x, y = commands[index].split(" ")
  done = False    # To avoid repeating `failed += 1`
  if operand in operators.keys():   # Print equation beforehand, give space for result
    print(x, operand, y, end=" ")
  try:
    print('=', float_resolver(operators[operand](to_num(x), to_num(y))))
    done = True
  except ZeroDivisionError:
    safe_error("can't divide by zero")
  except OverflowError:   # For exponentiations
    safe_error("result is out of range")
  except TypeError:
    safe_error("unsupported type detected")
  except ValueError:
    safe_error("invalid value detected")
  except KeyError:
    print(f"✗ unknown operator: {operand}")
  finally:  # Just being clever lol (boolean values are just 1 for true, 0 for false)
    solved += done
    failed += not done
  # Recursion is bad if the commands are alot cause of recursion limit, say there are 1001 commands and limit is 1000
  # You can use for-loop or while-loop instead, and is actually more recommended when dealing with math stuff
  # Used recursion because test case is very small
  run_calculator(commands, index=index+1, inScores=(solved, failed))

def main() -> None:
  commands = ["+ 7 5", "* 2.5 4", "/ 9 0", "? 1 2", "q"]
  run_calculator(commands)

if __name__ == "__main__":
  main()