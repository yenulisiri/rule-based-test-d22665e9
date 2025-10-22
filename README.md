# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers, calculate a + b, return and store the sum (FR-001).",
      "The system shall perform subtraction of two floating-point numbers, calculate a - b, return and store the difference (FR-002).",
      "The system shall perform multiplication of two floating-point numbers, calculate a \u00d7 b, return and store the product (FR-003).",
      "The system shall perform division of two floating-point numbers, calculate a \u00f7 b, return and store the quotient, and raise ValueError when b = 0 (FR-004).",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve the current result (FR-005).",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of clear option (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and display the current result (FR-007).",
      "The system shall handle user menu selection (accept choices 1-6) and floating-point number input, validating input format and handling invalid entries (FR-008).",
      "The system shall execute selected operations, get two numbers from the user, perform the operation, and display the result in format \"num1 operator num2 = result\" (FR-009).",
      "The system shall manage application startup (display welcome message, enter main loop), continuously display menu until exit is selected, and gracefully terminate with a goodbye message (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "The Calculator Application is a console-based program.",
      "The application operates independently without external dependencies or network connectivity requirements.",
      "Platform: Cross-platform (Windows, macOS, Linux).",
      "Runtime: Python 3.x environment.",
      "Interface: Command-line terminal/console.",
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "composition",
        "label": "manages/uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Display Menu, Current Result"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectMenuOption(choice: '1')"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(num1: float)"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(num2: float)"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(num1, num2)"
        },
        {
          "order": 10,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum (new_result)"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayResult(num1 + num2 = new_result)"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC-ADD"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC-SUB"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC-MUL"
          },
          {
            "name": "Perform Division",
            "alias": "UC-DIV"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC-CLR"
          },
          {
            "name": "Exit Application",
            "alias": "UC-EXIT"
          },
          {
            "name": "View Calculator Menu",
            "alias": "UC-MENU"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC-ADD"
        },
        {
          "from": "A1",
          "to": "UC-SUB"
        },
        {
          "from": "A1",
          "to": "UC-MUL"
        },
        {
          "from": "A1",
          "to": "UC-DIV"
        },
        {
          "from": "A1",
          "to": "UC-CLR"
        },
        {
          "from": "A1",
          "to": "UC-EXIT"
        },
        {
          "from": "A1",
          "to": "UC-MENU"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-d22665e9/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-d22665e9/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
