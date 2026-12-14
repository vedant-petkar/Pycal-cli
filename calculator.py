def add(a, b):
  return a + b


def subtract(a, b):
  return a - b


def multiply(a, b):
  return a * b


def divide(a, b):
  if b == 0:
    return "Error: Cannot divide by zero!"
  return a / b


history = []

print("=== Welcome to PyCalc ===")
print("Commands: +, -, *, /, history, exit")

while True:
  op = input("\nChoose operation or command: ").strip().lower()

  if op == "exit":
    print("Goodbye!")
    break

  if op == "history":
    if not history:
      print("No calculations yet.")
    else:
      print("\n--- Calculation History ---")
      for item in history:
        print(item)
    continue

  if op not in ["+", "-", "*", "/"]:
    print("Invalid operation! Please try again.")
    continue

  try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
  except ValueError:
    print("Invalid input! Please enter numbers only.")
    continue

  if op == "+":
    result = add(num1, num2)
  elif op == "-":
    result = subtract(num1, num2)
  elif op == "*":
    result = multiply(num1, num2)
  elif op == "/":
    result = divide(num1, num2)

  print("Result:", result)

  # Save valid calculations to history
  if isinstance(result, float):
    history.append(f"{num1} {op} {num2} = {result}")