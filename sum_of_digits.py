a = int(input("Enter the number: "))

digit_sum = 0

while a != 0:
    digit_sum += a % 10  
    a //= 10             

print("Sum of digits of the given number is:", digit_sum)