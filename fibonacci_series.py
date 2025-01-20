a, b = 0, 1

print(a)
print(b)

while b < 100:
    sum = a + b 
    a = b     
    b = sum   
    if b > 100:  
        break

    print(sum)  # Print the current Fibonacci number
