def list_operations():
    # Get user input for the list
    user_input = input("Enter a list of elements separated by commas: ")
    user_list = [item.strip() for item in user_input.split(',')]  # Create a list from input

    print("\nOriginal List:")
    print(user_list)

    # 1. Append an element
    element_to_append = input("\nEnter an element to append: ")
    user_list.append(element_to_append)
    print("List after appending:", user_list)

    # 2. Insert an element at a specific index
    index_to_insert = int(input("\nEnter the index to insert an element: "))
    element_to_insert = input("Enter the element to insert: ")
    user_list.insert(index_to_insert, element_to_insert)
    print("List after inserting:", user_list)

    # 3. Remove an element
    element_to_remove = input("\nEnter an element to remove: ")
    user_list.remove(element_to_remove)
    print("List after removing:", user_list)

    # 4. Pop an element (remove and return it)
    popped_element = user_list.pop()  # Pops the last element by default
    print("Popped element:", popped_element)
    print("List after popping:", user_list)

    # 5. Get the length of the list
    print("\nLength of the list:", len(user_list))

    # 6. Sort the list
    user_list.sort()
    print("Sorted list:", user_list)

    # 7. Reverse the list
    user_list.reverse()
    print("Reversed list:", user_list)

    # 8. Count occurrences of an element
    element_to_count = input("\nEnter an element to count its occurrences: ")
    count = user_list.count(element_to_count)
    print(f"Count of '{element_to_count}':", count)

    # 9. Find the index of an element
    element_to_find = input("\nEnter an element to find its index: ")
    if element_to_find in user_list:
        index = user_list.index(element_to_find)
        print(f"Index of '{element_to_find}':", index)
    else:
        print(f"'{element_to_find}' is not in the list.")

    # 10. Clear the list
    user_list.clear()
    print("List after clearing:", user_list)

if __name__ == "__main__":
    list_operations()