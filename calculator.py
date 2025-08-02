# input for num1
num1 = float(input("Enter the first number: "))
#input for operation
operation = input("Enter the operation (+, -, *, /): ")
#input for num2
num2 = float(input("Enter the second number: "))

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    # Add a check to prevent division by zero.
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Cannot divide by zero."
else:
    result = "Error: Invalid operation."

# Print the final result.
print(f"{num1} {operation} {num2} = {result}")
