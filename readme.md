# Continuous CLI Calculator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![OOP](https://img.shields.io/badge/Design-OOP-6C63FF?style=for-the-badge)

**A stateful, extensible command-line calculator built with Python's standard library.**

**Directly executable from terminal**
Feel free to download and learn..

[Features](#features) · [Architecture](#architecture) · [Tech Stack](#tech-stack) · [Getting Started](#getting-started) · [Usage](#usage)

</div>

---

## Overview

**Continuous CLI Calculator** is an interactive command-line arithmetic application implemented in Python using Object-Oriented Programming principles.

Unlike a basic calculator that evaluates independent expressions, this application maintains an internal **accumulator** that continuously stores the result of each operation. This allows users to perform a sequence of calculations without repeatedly entering intermediate results.

The project focuses on clean code organization, dynamic operator mapping, input validation, exception handling, and efficient operation lookup while remaining completely dependency-free.

---

## Features

| Feature                        | Description                                                                                          |
| ------------------------------ | ---------------------------------------------------------------------------------------------------- |
| **Continuous Calculation**     | Maintains an internal accumulator across multiple arithmetic operations                              |
| **Multiple Operations**        | Supports addition, subtraction, multiplication, division, floor division, modulo, and exponentiation |
| **Object-Oriented Design**     | Encapsulates calculator state and operations inside the `ContinuousCalculator` class                 |
| **Dynamic Operator Mapping**   | Uses Python's `operator` module and dictionary-based function mapping                                |
| **Input Validation**           | Continuously validates numeric input and rejects invalid values                                      |
| **Error Handling**             | Safely handles division-by-zero, modulo-by-zero, and invalid operators                               |
| **Memory Reset**               | Allows the current accumulator to be cleared using the `c` command                                   |
| **Graceful Exit**              | Supports `exit` and `q` commands from the interactive interface                                      |
| **Type Hints**                 | Uses Python type annotations for improved readability and maintainability                            |
| **Zero External Dependencies** | Built entirely using Python's standard library                                                       |

---

## Architecture

The application follows a simple architecture that separates calculator logic from command-line interaction.

```text
┌─────────────────────────────────────────────────────────────┐
│                     Command-Line Interface                  │
│                                                             │
│                         main()                              │
│                                                             │
│  Initial Number → Operator → Next Number → Result           │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                 ContinuousCalculator                       │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐  │
│  │                    Accumulator                        │  │
│  │                                                       │  │
│  │  current_value → set_value() → clear()               │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐  │
│  │                 Operation Mapping                    │  │
│  │                                                       │  │
│  │  +   → operator.add                                  │  │
│  │  -   → operator.sub                                  │  │
│  │  *   → operator.mul                                  │  │
│  │  /   → operator.truediv                              │  │
│  │  //  → operator.floordiv                             │  │
│  │  %   → operator.mod                                  │  │
│  │  **  → operator.pow                                  │  │
│  └───────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                    Python Standard Library                  │
│                                                             │
│              operator  │  typing  │  sys                   │
└─────────────────────────────────────────────────────────────┘
```

### Calculation Flow

```text
User Input
    │
    ▼
Initial Number
    │
    ▼
Set Accumulator
    │
    ▼
Select Operator
    │
    ▼
Validate Operator
    │
    ▼
Enter Next Number
    │
    ▼
Validate Numeric Input
    │
    ▼
Apply Operation
    │
    ├── Invalid / Division by Zero
    │           │
    │           ▼
    │      Display Error
    │
    ▼
Update Accumulator
    │
    ▼
Display Result
    │
    ▼
Continue Operation
```

---

## Supported Operations

| Operator | Operation               | Example         |
| :------: | ----------------------- | --------------- |
|    `+`   | Addition                | `10 + 5 = 15`   |
|    `-`   | Subtraction             | `10 - 5 = 5`    |
|    `*`   | Multiplication          | `10 * 5 = 50`   |
|    `/`   | Floating-Point Division | `10 / 5 = 2.0`  |
|   `//`   | Floor Division          | `10 // 3 = 3`   |
|    `%`   | Modulo                  | `10 % 3 = 1`    |
|   `**`   | Exponentiation          | `10 ** 2 = 100` |

---

## How It Works

The calculator maintains a single internal accumulator representing its current memory value.

A calculation begins with an initial number. The user can then continuously apply operations to the current value:

```text
Initial Number → Operation → Next Number → Updated Result → Operation → Next Number → ...
```

For example:

```text
Enter initial number: 10

[ Memory: 10 ]
Enter operator: *
Enter next number: 5

-> Result: 50

[ Memory: 50 ]
Enter operator: +
Enter next number: 25

-> Result: 75
```

After every successful operation, the result becomes the new value stored in the accumulator.

---

## Dynamic Operation Mapping

Arithmetic operations are dynamically mapped to functions from Python's built-in `operator` module:

```python
self._operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "//": operator.floordiv,
    "%": operator.mod,
    "**": operator.pow,
}
```

This approach avoids lengthy conditional statements for individual arithmetic operations and makes the operation mapping straightforward to extend.

When an operator is entered, the calculator performs a dictionary lookup and executes the corresponding function.

---

## Input Validation and Error Handling

The application continuously validates user input and prevents invalid values from terminating the program unexpectedly.

It handles:

* Invalid numeric input.
* Unsupported arithmetic operators.
* Division by zero.
* Modulo by zero.
* User-requested termination.

Example:

```text
Enter next number: abc

Invalid input. Enter a valid number.
```

Division-by-zero operations are handled while retaining the previous calculator memory:

```text
Error: Cannot divide or perform modulo by zero. (Memory retained: 100)
```

The accumulator is therefore not modified when an invalid arithmetic operation occurs.

---

## Memory Management

The calculator provides a memory-reset mechanism using the `c` command.

```text
[ Memory: 75 ]
Enter operator: c

Calculator reset.
```

The accumulator is reset to `0`, and a new calculation can then be started.

---

## Commands

| Command | Description                                               |
| :-----: | --------------------------------------------------------- |
|   `c`   | Clears the calculator memory and starts a new calculation |
|  `exit` | Exits the application                                     |
|   `q`   | Exits the application                                     |

The `exit` and `q` commands can be used during both initial number entry and subsequent calculations.

---

## Project Structure

```text
continuous-cli-calculator/
│
├── calculator.py
└── README.md
```

### Main Components

| Component              | Responsibility                                                                    |
| ---------------------- | --------------------------------------------------------------------------------- |
| `ContinuousCalculator` | Core calculator class responsible for accumulator state and arithmetic operations |
| `get_number_input()`   | Handles numeric input validation and sanitization                                 |
| `main()`               | Implements the interactive command-line interface and application flow            |
| `_operations`          | Maps supported operators to arithmetic functions                                  |

---

## Technical Implementation

### ContinuousCalculator

The `ContinuousCalculator` class encapsulates the calculator's state and functionality.

```python
class ContinuousCalculator:
    def __init__(self) -> None:
        self._accumulator: Number = 0
```

The current value is exposed through a read-only property:

```python
@property
def current_value(self) -> Number:
    return self._accumulator
```

The accumulator can be initialized or reset through:

```python
set_value(value)
clear()
```

Arithmetic operations are performed through:

```python
apply_operation(op, value)
```

---

### Type Handling

The calculator supports both integers and floating-point values through:

```python
Number = Union[int, float]
```

The input validation function converts numeric input into an appropriate Python numeric type.

For example:

```text
10    → int
10.5  → float
10.0  → int
```

---

## Complexity

Each arithmetic operation performs a constant number of validation, lookup, and assignment operations.

* **Operator Lookup:** O(1) average time
* **Operation Execution:** O(1) for the supported arithmetic operations
* **Auxiliary Space:** O(1)

The calculator maintains a fixed amount of application state regardless of the number of calculations performed.

---

## Tech Stack

| Component              | Technology                   |
| ---------------------- | ---------------------------- |
| Programming Language   | Python 3.11+                 |
| Programming Paradigm   | Object-Oriented Programming  |
| Command-Line Interface | Python Standard Input/Output |
| Arithmetic Operations  | Python `operator` module     |
| Type System            | Python `typing` module       |
| Process Control        | Python `sys` module          |
| External Dependencies  | None                         |

---

## Getting Started

### Prerequisites

* Python 3.11 or later
* Git

No third-party Python packages are required.

### Clone the Repository

```bash
git clone https://github.com/yourusername/continuous-cli-calculator.git
cd continuous-cli-calculator
```

### Run the Application

```bash
python calculator.py
```

The calculator will start directly in the terminal.

---

## Usage

When the application starts, it displays the available operators:

```text
=== Continuous Physical Calculator ===

Operators:
 + : Addition
 - : Subtraction
 * : Multiplication
 / : Division
 // : Floor Division
 % : Modulo
 ** : Exponentiation

Commands: Type 'exit' or 'q' at any time to quit | 'c' to clear memory
```

The user is then prompted to enter an initial number.

### Example Session

```text
Enter initial number: 20

[ Memory: 20 ]
Enter operator: *
Enter next number: 5

-> Result: 100

[ Memory: 100 ]
Enter operator: -
Enter next number: 30

-> Result: 70

[ Memory: 70 ]
Enter operator: **
Enter next number: 2

-> Result: 4900
```

---

## Error Handling Example

```text
Enter initial number: 100

[ Memory: 100 ]
Enter operator: /

Enter next number: 0

Error: Cannot divide or perform modulo by zero.
(Memory retained: 100)
```

The previous accumulator value is retained after the failed operation.

---

## Design Principles

### Encapsulation

Calculator state is maintained internally through the `_accumulator` attribute and accessed through controlled methods and properties.

### Separation of Concerns

Input validation, calculator logic, and CLI control are handled through separate functions and methods.

### Extensibility

Arithmetic operations are represented through a dictionary-based mapping, allowing additional operations to be integrated without restructuring the core calculation logic.

### Defensive Programming

Invalid user input and mathematically invalid operations are explicitly validated before execution.

### Standard Library First

The application avoids unnecessary third-party dependencies and relies entirely on Python's standard library.

---

## Key Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming in Python.
* Encapsulation and state management.
* Dynamic function mapping.
* Python type hints.
* Input sanitization and validation.
* Exception handling.
* Command-line application development.
* Dictionary-based operation dispatch.
* Time and space complexity analysis.
* Dependency-free Python development.

---



