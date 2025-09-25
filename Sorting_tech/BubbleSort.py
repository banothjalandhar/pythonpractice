def bubble():
    # Input array
    x = list(map(int, input("Enter space-separated numbers: ").split()))

    # Outer loop for each element in the array
    for i in range(len(x)):
        # Inner loop to compare adjacent elements
        for j in range(len(x) - 1):
            # If the current element is greater than the next element, swap them
            if x[j] > x[j + 1]:
                x[j], x[j + 1] = x[j + 1], x[j]

    # Print the sorted array
    print("Sorted array:", x)

# Call the function
bubble()
