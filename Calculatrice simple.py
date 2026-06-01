number_a = int(input("Enter a number: "))
number_b = int(input("Enter a number: "))
operation = input("Enter an operation (+, -, *, /): ")
if operation == "+":
    print("The result is: ", number_a + number_b)
elif operation == "-":
    print("The result is: ", number_a - number_b)
elif operation == "*":
    print("The result is: ", number_a * number_b)
elif operation == "/":
    if number_b != 0:
        print("The result is: ", number_a / number_b)
    else:
        print("Error: Division by zero is not allowed.")   