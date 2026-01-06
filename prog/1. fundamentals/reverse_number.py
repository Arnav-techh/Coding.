n = int(input("Enter the number: "))
rev = 0
temp = n

while temp > 0:
    digit = temp % 10          # Get the last digit
    rev = rev * 10 + digit     # Append digit to reversed number
    temp = temp // 10          # Remove the last digit

print("Reversed number is:", rev)
