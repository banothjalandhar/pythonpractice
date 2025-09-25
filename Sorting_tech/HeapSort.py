def heapify(arr, n, i):
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < n and arr[i] < arr[l]:
        largest = l

    if r < n and arr[largest] < arr[r]:
        largest = r

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heapSort(arr):
    n = len(arr)

    # Build max heap
    for i in range(n // 2, -1, -1):
        heapify(arr, n, i)

    # Heap sort
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # Swap root with last unsorted element
        heapify(arr, i, 0)

arr = list(map(int, input("Enter space-separated numbers: ").split()))

if len(arr) >= 1:
    print("unsorted array", arr)

    heapSort(arr)
    n = len(arr)
    print("Sorted array is", arr)

else:
    print("no numbers provided")
