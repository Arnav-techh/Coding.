def string_operations():
    # Get user input
    user_string = input("Enter a string: ")

    # Display the original string
    print("\nOriginal String:")
    print(user_string)

    # 1. Length of the string
    print("\nLength of the string:")
    print(len(user_string))

    # 2. Convert to uppercase
    print("\nUppercase:")
    print(user_string.upper())

    # 3. Convert to lowercase
    print("\nLowercase:")
    print(user_string.lower())

    # 4. Capitalize the first letter
    print("\nCapitalize:")
    print(user_string.capitalize())

    # 5. Title case
    print("\nTitle Case:")
    print(user_string.title())

    # 6. Swap case
    print("\nSwap Case:")
    print(user_string.swapcase())

    # 7. Strip whitespace
    print("\nStripped String (whitespace removed):")
    print(user_string.strip())

    # 8. Find a substring
    substring = input("\nEnter a substring to find: ")
    print("\nFind Substring:")
    print(user_string.find(substring))

    # 9. Replace a substring
    old_substring = input("\nEnter a substring to replace: ")
    new_substring = input("Enter the new substring: ")
    print("\nReplaced String:")
    print(user_string.replace(old_substring, new_substring))

    # 10. Split the string
    print("\nSplit String:")
    print(user_string.split())

    # 11. Join a list of strings
    join_string = input("\nEnter a string to join with (comma): ")
    print("\nJoined String:")
    print(join_string.join(user_string.split()))

    # 12. Check if the string is alphanumeric
    print("\nIs Alphanumeric:")
    print(user_string.isalnum())

    # 13. Check if the string is alphabetic
    print("\nIs Alphabetic:")
    print(user_string.isalpha())

    # 14. Check if the string is numeric
    print("\nIs Numeric:")
    print(user_string.isdigit())

    # 15. Check if the string is in lowercase
    print("\nIs Lowercase:")
    print(user_string.islower())

    # 16. Check if the string is in uppercase
    print("\nIs Uppercase:")
    print(user_string.isupper())

    # 17. Count occurrences of a substring
    count_substring = input("\nEnter a substring to count its occurrences: ")
    print("\nCount of Substring:")
    print(user_string.count(count_substring))

    # 18. Check if the string starts with a specific substring
    start_substring = input("\nEnter a substring to check if the string starts with it: ")
    print("\nStarts with:")
    print(user_string.startswith(start_substring))

    # 19. Check if the string ends with a specific substring
    end_substring = input("\nEnter a substring to check if the string ends with it: ")
    print("\nEnds with:")
    print(user_string.endswith(end_substring))

if __name__ == "__main__":
    string_operations()