# Quick sort in Python

# function to find the partition position
def partition(array, low, high): #([321], 0, 2)

  # choose the rightmost element as pivot
  pivot = array[high] #1

  # pointer for greater element
  i = low - 1 #-1

  # traverse through all elements
  # compare each element with pivot
  for j in range(low, high): #j=0,1
    if array[j] <= pivot: #3<=1
      # if element smaller than pivot is found
      # swap it with the greater element pointed by i
      i = i + 1

      # swapping element at i with element at j
      (array[i], array[j]) = (array[j], array[i])

  # swap the pivot element with the greater element specified by i
  (array[i + 1], array[high]) = (array[high], array[i + 1]) #321=

  # return the position from where partition is done
  return i + 1

# function to perform quicksort
def quickSort(array, low, high):
  if low < high:

    # find pivot element such that
    # element smaller than pivot are on the left
    # element great   er than pivot are on the right
    pi = partition(array, low, high)

    # recursive call on the left of pivot
    quickSort(array, low, pi - 1)

    # recursive call on the right of pivot
    quickSort(array, pi + 1, high)


#array =[3,2,1]
array = list(map(int, input("Enter space-separated numbers: ").split()))
if len(array)>=1:

  print("Unsorted Array")
  print(array)

  size = len(array)

  quickSort(array, 0, size - 1) #([321], 0, 2)

  print('Sorted Array in Ascending Order:')
  print(array)
else:
  print("no numbers are provided")
