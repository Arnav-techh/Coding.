num1 = float(input("Enter the 1st operand: "))
op = input("Enter operator either + or - or * or / : ")
num2 = float(input("Enter 2nd operand: "))
print()  

if op == '+':
    result = num1 + num2
    print("Result is", result)
elif op == '-':
    result = num1 - num2
    print("Result is", result)
elif op == '*':
    result = num1 * num2
    print("Result is", result)
elif op == '/':
    if num2 != 0:  
        result = num1 / num2
        print("Result is", result)
    else:
        print("Error! Division by zero.")
else:
    print("Error! Operator is not correct.")
