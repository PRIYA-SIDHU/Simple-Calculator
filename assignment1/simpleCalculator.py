#Simple Calculator Program


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform arithmetic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
floor_division = num1 // num2
modulus = num1 % num2
exponentiation = num1 ** num2

# Display the results
print("\nResults:")
print(f"Addition (+)of two numbers: {addition}")
print(f"Subtraction (-)of two numbers: {subtraction}")
print(f"Multiplication (*)of two numbers: {multiplication}")
print(f"Division (/)of two numbers: {division}")
print(f"Floor Division (//)of two numbers: {floor_division}")
print(f"Modulus (%)of two numbers: {modulus}")
print(f"Exponentiation (**): {exponentiation}")