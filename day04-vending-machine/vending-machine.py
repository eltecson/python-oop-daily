from abc import ABCMeta, abstractmethod
from typing import NoReturn, Self

class Item:
  def __init__(self, name: str, price: int | float, count: int) -> None:
    self.name = name
    self.price = price
    self.count = count
    self.total = count

  # This is useless, ignore it
  def __repr__(self) -> str:
    return f"Item({self.name}, {self.price}, {self.count}/{self.total})"

class VendingMachine:
  def __init__(self, items: dict) -> None:
    self._items = {name: Item(name, price, count) for name, (price, count) in items.items()}
    print(self._items)
    self._state = self._new_state(IdleVMState)
    self.current_item, self.cash_stored = None, None

  def _new_state(self, state: VendingMachineState, current_item: str | None = None) -> None:
    self.cash_stored = 0
    self._state = state
    self.current_item = self.get_item(current_item) if isinstance(current_item, str) else None

  # Just pays for current item, returns change/missing
  def pay(self, cash_in: int | float) -> int | float:
    if cash_in >= self.current_item.price:
      self.set_item(count=(self.current_item.count - 1))
    return cash_in - self.current_item.price

  def get_item(self, item: str) -> Item:
    try:
      return self._items[item]
    except KeyError as e:
      raise NameError(f"Item \"{item}\" doesn't exist in the Vending Machine.") from e

  def set_item(self, **kwargs) -> None:
    for attr, value in kwargs.items():
      self._items.setattr(self.current_item.name, attr, value)

  def message(self, msg: str) -> None:
    print(f"[{self._state._name}] {msg}")

  # Delegate to the state classes
  def insert(self, cash: int | float) -> None:
    self._state.insert(self, cash)

  def pick(self, item: str) -> None:
    self._state.pick(self, item)

# VM State Abstract Base Class
class VendingMachineState(metaclass=ABCMeta):
  # Forbidden Actions
  @staticmethod
  def CannotSkipError(current_state: Self, next_state: Self) -> RuntimeError:
    return RuntimeError(f"can't go directly to {next_state._name}, currently in {current_state._name} state")

  def SameStateError(current_state: Self) -> RuntimeError:
    return RuntimeError(f"already in {current_state._name} state")

  @staticmethod
  @abstractmethod
  def insert(vm: VendingMachine, cash: int | float) -> None:
    pass

  @staticmethod
  @abstractmethod
  def pick(vm: VendingMachine, item: str) -> None:
    pass

  # State Changing Methods
  @classmethod
  @abstractmethod
  def idle(cls, vm: VendingMachine) -> None:
    pass

  @classmethod
  @abstractmethod
  def paying(cls, vm: VendingMachine, item: str) -> None:
    pass

  @classmethod
  @abstractmethod
  def dispensing(cls, vm: VendingMachine, change: int | float) -> None:
    pass

# VM States
class IdleVMState(VendingMachineState):
  _name = "IDLE"

  @staticmethod
  def insert(vm: VendingMachine, cash: int | float) -> NoReturn:
    raise RuntimeError(f"can't insert money while {IdleVMState._name}")

  @staticmethod
  def pick(vm: VendingMachine, item: str) -> None:
    IdleVMState.paying(vm, item)

  # Changing states
  @classmethod
  def idle(cls, vm: VendingMachine) -> NoReturn:
    raise RuntimeError(f"already in {IdleVMState._name} state")

  @classmethod
  def paying(cls, vm: VendingMachine, item: str) -> None:
    vm._new_state(PayingVMState, current_item=item)
    vm.message(f"{item}: ₱{vm.current_item.price:.2f}")

  @classmethod
  def dispensing(cls, vm: VendingMachine, change: int | float) -> NoReturn:
    raise VendingMachineState.CannotSkipError(cls, DispensingVMState)

class PayingVMState(VendingMachineState):
  _name = "PAYING"

  @staticmethod
  def insert(vm: VendingMachine, cash: int | float) -> None:
    change = vm.pay(cash)
    if change < 0:
      vm.message(f"₱{cash:.2f} in | ₱{abs(change):.2f} to go")
    else:
      PayingVMState.dispensing(vm, change)

  @staticmethod
  def pick(vm: VendingMachine, item: str) -> NoReturn:
    raise RuntimeError(f"can't pick {item}, currently processing {vm.current_item.name} item")

  # Changing states
  @classmethod
  def idle(cls, vm: VendingMachine) -> NoReturn:
    raise VendingMachine.CannotSkipError(cls, IdleVMState)

  @classmethod
  def paying(cls, vm: VendingMachine, item: str) -> None:
    raise VendingMachine.SameStateError(cls)

  @classmethod
  def dispensing(cls, vm: VendingMachine, change: int | float) -> NoReturn:
    current_item = vm.current_item.name   # To avoid performance issues (specifically avoid repeating get_item)
    current_count = vm.current_item.count
    current_total = vm.current_item.total
    vm._new_state(DispensingVMState)
    vm.message(f"{current_item} → change: ₱{change:.2f}")
    vm._new_state(IdleVMState)
    vm.message(f"{current_item} left: {current_count}/{current_total}")

class DispensingVMState(VendingMachineState):
  _name = "DISPENSING"

  # Honestly, dont even need the methods for this one state lol
  # I only needed the _name for this one, but I still need to implement them
  @staticmethod
  @abstractmethod
  def insert(vm: VendingMachine, cash: int | float) -> None:
    pass

  @staticmethod
  @abstractmethod
  def pick(vm: VendingMachine, item: str) -> None:
    pass

  # State Changing Methods
  @classmethod
  @abstractmethod
  def idle(cls, vm: VendingMachine) -> None:
    pass

  @classmethod
  @abstractmethod
  def paying(cls, vm: VendingMachine, item: str) -> None:
    pass

  @classmethod
  @abstractmethod
  def dispensing(cls, vm: VendingMachine, change: int | float) -> None:
    pass

def main() -> None:
  vm = VendingMachine({"Cola": (25, 5)})
  actions = [("insert", 10), ("pick", "Cola"), ("insert", 10), ("insert", 20)]
  for action, value in actions:
    try:
      getattr(vm, action)(value)
    except RuntimeError as err:
      print(f"✗ {err}")
  print(f"[{vm.state}] Cola left: {vm.stock('Cola')}/5")

if __name__ == "__main__":
  main()