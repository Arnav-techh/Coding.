n = str(input("Enter the number: "))
sum = 0

for i in str(n):
    sum += int(i)       # sum = 0 + 1 = 1  (i = 1)
                        # sum = 1 + 2 = 3  (i = 2)
                        # sum = 3 + 3 = 6  (i = 3)
                        # sum = 6 + 4 = 10 (i = 4)

print("Sum of digits is:", sum)
