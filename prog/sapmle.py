# Given list
numbers = [1, 2, 4, 5, 6, 3]

# To store the pairs
pairs = []

# Loop through the list to find pairs
for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        if numbers[i] + numbers[j] == 9:
            pairs.append((numbers[i], numbers[j]))

# Print the pairs
for pair in pairs:
    print(pair)
