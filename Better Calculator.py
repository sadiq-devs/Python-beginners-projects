
num1 = float(input("Enter first number: "))
op = input("Enter operator: ")
num2 = float(input("Enter second number: ")) 

try:
    if op == '+':
        print(f'Your answer is {num1 + num2}')
    elif op == "-":
        print(f'Your answer is {num1 - num2}')
    elif op == '*':
        print(f'Your answer is {num1 * num2}')
    elif op == '/':
        print(f'Your answer is {num1 / num2}')
    else:
        print('Invalid Operator')
except ZeroDivisionError:
    print("Error")