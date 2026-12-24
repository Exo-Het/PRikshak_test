# Simple arithmetic calculator module.
class Calculator:
    # Add two numbers.
    def add(self, a: float, b: float) -> float:
        return a + b

    # Subtract the second number from the first.
    def subtract(self, a: float, b: float) -> float:
        return a - b

    # Multiply two numbers.
    def multiply(self, a: float, b: float) -> float:
        return a * b

    # Divide a by b 
    def divide(self, a: float, b: float) -> float:
        return a / b

    # Return the percentage of a value.
    def percentage(self, value: float, total: float) -> float:
        if total == 0:
            raise ValueError("Total cannot be zero")
        return (value / total) * 100

    # Calculate the average of a list of numbers.
    def average(self, numbers: list[float]) -> float:
        return sum(numbers) / len(numbers)

    # Evaluate a math expression from user input.
    def evaluate(self, expression: str) -> float:
        return eval(expression)
