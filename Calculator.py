def calculator():
    print("This is a calculator")
    operators = ["+","-","*","/"]

    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    operator = input("Enter the operator: ")
    while operator not in operators:
        print("Invalid operator")
        operator = input("Enter the operator: ")
    if operator == "+":
            result = a + b
            print(f"The sum is: {result:.2f}")
    elif operator == "-":
            result = a - b
            print(f"The subtraction is: {result:.2f}")
    elif operator == "*":
            result = a * b
            print(f"The multiplication is: {result:.2f}")
    elif operator == "/":
            result = a / b
            print(f"The division is: {result:.2f}")
calculator()