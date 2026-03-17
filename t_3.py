class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero is not allowed."
        return a / b

    def subtract(self, a, b):
        return a - b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    calc = Calculator()
    print("This is a simple calculator")

    while True:
        op = input("\nEnter the operator (*, +, /, -) or 'q' to quit: ").strip()

        if op.lower() == 'q':
            print("Stopping.....")
            break

        if op not in ['*', '/', '+', '-']:
            print("Wrong operator. Please try again.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        if op == '+':
            result = calc.add(a, b)
            print(f"Addition:\n{a} + {b} = {result}")
        elif op == '-':
            result = calc.subtract(a, b)
            print(f"Subtraction:\n{a} - {b} = {result}")
        elif op == '*':
            result = calc.multiply(a, b)
            print(f"Product:\n{a} * {b} = {result}")
        elif op == '/':
            result = calc.divide(a, b)
            print(f"Division:\n{a} / {b} = {result}")

main()   
