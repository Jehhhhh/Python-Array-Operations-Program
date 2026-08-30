
numbers = [35, 25, 5, 15, 50]

while True:
    print("\n===== LIST OPERATIONS =====")
    print("1. Display all elements")
    print("2. Find largest value")
    print("3. Find smallest value")
    print("4. Calculate average")
    print("5. Update an element")
    print("6. Insert a new element")
    print("7. Delete an element")
    print("8. Linear search")
    print("9. Sort the list")
    print("10. Binary search")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAll elements:", numbers)

    elif choice == "2":
        print("\nLargest value:", max(numbers))

    elif choice == "3":
        print("\nSmallest value:", min(numbers))

    elif choice == "4":
        average = sum(numbers) / len(numbers)
        print("\nAverage:", average)

    elif choice == "5":
        print("\nCurrent list:", numbers)

        index = int(input("Enter the index to update: "))
        new_value = int(input("Enter the new value: "))

        if 0 <= index < len(numbers):
            numbers[index] = new_value
            print("Element updated successfully!")
            print("Updated list:", numbers)
        else:
            print("Invalid index.")

    elif choice == "6":
        print("\nCurrent list:", numbers)

        index = int(input("Enter the index to insert: "))
        value = int(input("Enter the new value: "))

        if 0 <= index <= len(numbers):
            numbers.insert(index, value)
            print("Element inserted successfully!")
            print("Updated list:", numbers)
        else:
            print("Invalid index.")

    elif choice == "7":
        print("\nCurrent list:", numbers)

        index = int(input("Enter the index to delete: "))

        if 0 <= index < len(numbers):
            numbers.pop(index)
            print("Element deleted successfully!")
            print("Updated list:", numbers)
        else:
            print("Invalid index.")

    elif choice == "8":
        value = int(input("Enter the value to search: "))

        found = False

        for i in range(len(numbers)):
            if numbers[i] == value:
                print("Value found at index:", i)
                found = True
                break

        if found == False:
            print("Value not found.")

    elif choice == "9":
        numbers.sort()
        print("\nList sorted successfully!")
        print("Sorted list:", numbers)

    elif choice == "10":
        numbers.sort()

        print("\nSorted list:", numbers)
        value = int(input("Enter the value to search: "))

        low = 0
        high = len(numbers) - 1
        found = False

        while low <= high:
            middle = (low + high) // 2

            if numbers[middle] == value:
                print("Value found at index:", middle)
                found = True
                break

            elif numbers[middle] < value:
                low = middle + 1

            else:
                high = middle - 1

        if found == False:
            print("Value not found.")

    elif choice == "11":
        print("\nProgram ended.")
        break

    else:
        print("\nInvalid choice. Please try again.")