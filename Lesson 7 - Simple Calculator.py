#Lesson 7 - Simple Calculator

operator = input("Please insert an operator (Addition:+; Substraction:-; Multiplication:*; Division:/)")
num1 = float(input("Please insert the first number:"))
num2 = float(input("Please insert the second number:"))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
    print("Invalid operation")

print(f"The result is {round(result,2)}")