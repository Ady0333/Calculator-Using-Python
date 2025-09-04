a = int(input("Enter your first number :- "))
b = int(input("Enter your second number :- "))

print("Enter the operation you want to perform.")
operations = str(input("+,-,/,*\n"))

if operations == "+":
    print(a + b)
elif operations == "-":
    print(a - b)
elif operations == "/":
    print(a / b)
elif operations == "*":
    print(a * b)
else:
    print("Select proper operation")
