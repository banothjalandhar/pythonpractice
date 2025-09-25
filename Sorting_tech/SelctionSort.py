# Selection sort in Python
def selectionSort(data, size):
    for i in range(size):#0
        min_indx = i

        for j in range(i + 1, size):

            # to sort in descending order, change > to < in this line
            # select the minimum element in each loop
            if data[j] < data[min_indx]:
                min_indx = j

        # put min at the correct position
        (data[i], data[min_indx]) = (data[min_indx], data[i])


data = list(map(int, input("Enter space-separated numbers: ").split())) #3 2 1
size = len(data)
selectionSort(data, size)
print('Sorted Array in Ascending Order:')
print(data)
print(size)