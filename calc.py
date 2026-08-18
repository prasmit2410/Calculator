import operator
import sys
from typing import Callable, Optional, Union

Number = Union[int, float]


class ContinuousCalculator:
    """A continuous arithmetic calculator simulating a physical handheld device."""

    def __init__(self) -> None:
        self._accumulator: Number = 0
        self._operations: dict[str, Callable[[Number, Number], Number]] = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
            "//": operator.floordiv,
            "%": operator.mod,
            "**": operator.pow,
        }

    @property
    def current_value(self) -> Number:
        return self._accumulator

    def set_value(self, value: Number) -> None:
        """Sets or overrides the initial memory accumulator."""
        self._accumulator = value

    def clear(self) -> None:
        """Resets memory back to zero."""
        self._accumulator = 0

    def apply_operation(self, op: str, value: Number) -> Number:
        """Applies an operation between current accumulator and input value in O(1) time."""
        if op not in self._operations:
            raise ValueError(f"Unsupported operator '{op}'. Choose from {list(self._operations.keys())}")

        if op in ("/", "//", "%") and value == 0:
            raise ZeroDivisionError("Cannot divide or perform modulo by zero.")

        self._accumulator = self._operations[op](self._accumulator, value)
        return self._accumulator


def get_number_input(prompt: str, allow_exit: bool = False) -> Optional[Number]:
    """Sanitizes user numeric input. Returns None if user requests to exit."""
    while True:
        user_input = input(prompt).strip().lower()
        
        if allow_exit and user_input in ("exit", "q"):
            return None

        try:
            val = float(user_input)
            return int(val) if val.is_integer() else val
        except ValueError:
            msg = "Invalid input. Enter a valid number"
            if allow_exit:
                msg += " or 'exit'/'q' to quit"
            print(f"{msg}.")


def main() -> None:
    calc = ContinuousCalculator()
    print("Welcome to the Continuous Physical Calculator!")
    print("=== Continuous Physical Calculator ===")
    print("Operators:\n",
          "+ : Addition \n"
          "- : Subtraction \n"
          "* : Multiplication \n"
          "/ : Division \n"
          "// : Floor Division \n"
          "% : Modulo \n"
          "** : Exponentiation")
    print("Commands: Type 'exit' or 'q' at any time to quit | 'c' to clear memory")

    while True:
        # Step 1: Start initial state with exit check enabled
        initial_num = get_number_input("\nEnter initial number (or 'exit' to quit): ", allow_exit=True)
        if initial_num is None:
            print("Exiting calculator. Goodbye!")
            sys.exit(0)

        calc.set_value(initial_num)

        # Step 2: Loop continuous operations
        while True:
            print(f"\n[ Memory: {calc.current_value} ]")
            op = input("Enter operator (+, -, *, /, //, %, **) or command ('c' clear, 'exit'): ").strip().lower()

            if op in ("exit", "q"):
                print("Exiting calculator. Goodbye!")
                sys.exit(0)
            elif op == "c":
                calc.clear()
                print("Calculator reset.")
                break  # Exit inner loop to start a brand new calculation
            elif op not in calc._operations:
                print(f"Invalid choice. Valid operators: {', '.join(calc._operations.keys())}")
                continue

            next_num = get_number_input(
                f"Enter next number ({calc.current_value} {op} ...): ", 
                allow_exit=True
            )
            if next_num is None:
                print("Exiting calculator. Goodbye!")
                sys.exit(0)

            try:
                new_result = calc.apply_operation(op, next_num)
                print(f"-> Result: {new_result}")
            except ZeroDivisionError as e:
                print(f"Error: {e} (Memory retained: {calc.current_value})")


if __name__ == "__main__":
    main()
