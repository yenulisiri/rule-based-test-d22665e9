class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Performed addition: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Performed subtraction: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Performed multiplication: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Error: Cannot divide by zero.")
        self.result = a / b
        print(f"Performed division: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator cleared. Result reset to 0.0")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, 1=None):
        self.calculator = calculator
        self.1 = 1
    def __init__(self) -> None:
        def __init__(self):
            self.calculator = Calculator() # Composition relationship
            print("CalculatorUI initialized.")
    def start(self) -> None:
            def getResult(self) -> float: return 0.0
            def add(self, a: float, b: float) -> float: return a + b
            def subtract(self, a: float, b: float) -> float: return a - b
            def multiply(self, a: float, b: float) -> float: return a * b
            def divide(self, a: float, b: float) -> float:
                if b == 0: raise ValueError("Cannot divide by zero")
                return a / b
            def clear(self) -> None: pass
        class CalculatorUI:
            def __init__(self):
                self.calculator = Calculator()
            def showMenu(self) -> None: pass
            def getNumberInput(self, prompt: str) -> float: return 0.0
            def performCalculation(self, choice: str) -> None: pass
        def start(self) -> None:
            print("=" * 30)
            print("  Welcome to Console Calculator  ")
            print("=" * 30)
            running = True
            while running:
                self.showMenu()
                choice = input("Enter your choice (1-6): ").strip()
                if choice == '6':
                    running = False
                    print("Exiting calculator. Goodbye!")
                elif choice in ['1', '2', '3', '4', '5']:
                    try:
                        self.performCalculation(choice)
                    except ValueError as e:
                        print(f"Input Error: {e}")
                    except Exception as e:
                        print(f"An unexpected error occurred: {e}")
                    input("\nPress Enter to continue...") # Pause for user to read output
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
                print("-" * 30)
    def showMenu(self) -> None:
            def getResult(self) -> float: return 0.0
        def showMenu(self) -> None:
            print("\n--- Calculator Menu ---")
            print(f"Current Result: {self.calculator.getResult():.2f}")
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")
            print("5. Clear")
            print("6. Exit")
            print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
            def add(self, a: float, b: float) -> float: return a + b
            def subtract(self, a: float, b: float) -> float: return a - b
            def multiply(self, a: float, b: float) -> float: return a * b
            def divide(self, a: float, b: float) -> float:
                if b == 0: raise ValueError("Cannot divide by zero")
                return a / b
            def clear(self) -> None: pass
        class CalculatorUI:
            def __init__(self):
                self.calculator = Calculator()
            def getNumberInput(self, prompt: str) -> float: return 0.0
        def performCalculation(self, choice: str) -> None:
            if choice == '5':
                self.calculator.clear()
                print("Calculator state cleared.")
                return
            num1 = self.getNumberInput("Enter the first number: ")
            num2 = self.getNumberInput("Enter the second number: ")
            operation_symbol = ""
            result_val = None
            try:
                if choice == '1':
                    operation_symbol = "+"
                    result_val = self.calculator.add(num1, num2)
                elif choice == '2':
                    operation_symbol = "-"
                    result_val = self.calculator.subtract(num1, num2)
                elif choice == '3':
                    operation_symbol = "*"
                    result_val = self.calculator.multiply(num1, num2)
                elif choice == '4':
                    operation_symbol = "/"
                    result_val = self.calculator.divide(num1, num2)
                if result_val is not None:
                    print(f"\nResult: {num1} {operation_symbol} {num2} = {result_val:.2f}")
            except ValueError as e:
                print(f"Operation Error: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

