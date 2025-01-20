a, b, c = map(float, input("Enter the 3 numbers: ").split())

if a >= b and a >= c:
    print("The greatest number is", a)
elif b >= a and b >= c:
    print("The greatest number is", b)
elif c >= a and c >= b:
    print("The greatest number is", c)
elif a == b == c:
    print("All numbers are equal.")