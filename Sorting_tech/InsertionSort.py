# Insertion sort in Python


def insertionSort(data): #3 2 1
    for i in range(1, len(data)): #i= 2
        temp = data[i] #1
        j = i - 1 #1

        # Compare temp with each element on the left of it until an element smaller than it is found
        # For descending order, change temp<data[j] to temp>data[j].
        while j >= 0 and temp < data[j]: #2<3 1<3
            data[j + 1] = data[j] #3 3 1, 2 3 3
            j = j - 1 #j=-1, j=0

        # Place temp at after the element just smaller than it.
        data[j + 1] = temp #data[0]=2 {2,3,1}#data[1]=1 {2,1,3}


data = list(map(int, input("Enter space-separated numbers: ").split()))
if len(data)>=1:
    insertionSort(data)
    print('Sorted Array:')
    print(data)
else:
    print("no numbers are provided")