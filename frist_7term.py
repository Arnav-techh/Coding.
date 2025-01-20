# A program to add the first seven terms of the series: 1 / !1 + 2 / !2 + 3 / !3 + ...

total_sum = 0.0
fact = 1.0

for i in range(1, 8):  
    fact *= i  
    total_sum += i / fact  

print("Sum is:", total_sum)
