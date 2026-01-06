a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print('First number is = ',a, 'Second number is = ',b)

num1= a,b
a,b = b,a
print("After Swapping the numbers")

print('First number is = ',a, 'Second number is = ',b)
num2= a,b

if (num1 == num2):
    print ("Both Numbers is same and swapped")
else:
    print ("Both Numbers are not same and swapped")