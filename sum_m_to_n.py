m = int(input("Enter the 1st number: "))
n = int(input("Enter the 2nd number: "))

total_sum = 0

if n < m:
    for x in range(n, m + 1):  
        total_sum += x
    print("The sum of the integers between the two numbers is", total_sum, ";")
elif m < n:
    print("Invalid numbers! Please try again.")
else:  # m == n
    total_sum = m  
    print("The sum is", total_sum)
