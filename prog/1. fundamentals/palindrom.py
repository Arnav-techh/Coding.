s = str(input("Enter the numbers : "))

revs = s[::-1]

print("The reverse of the entered number is : ",revs)

if (s == revs):
    print("The number is Palindrome")
else:
    print("The number is not Palindrome") 
