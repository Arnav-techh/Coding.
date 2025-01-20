# Program to display sum of series 1+1/2+1/3+1/4+...
n = int(input("Enter the value of n: "))

total_sum = 0

for i in range(1, n + 1):
    total_sum += 1 / i

print("Sum is: ", total_sum)