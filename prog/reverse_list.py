input_str = input("Enter the elements of the list separated by commas: ")
n = [int(x) for x in input_str.split(',')]
print("Your list is:", n)

# Print the reversed list
print("Reverse List is:", n[::-1])
