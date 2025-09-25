# # Binary Search in python
#
#
# def binarySearch(array, x, low, high):
#
#     # Repeat until the pointers low and high meet each other
#     while low <= high:
#         #mid = low + (high) // 2  It fails for large values of low and high. Specifically, it fails if the sum of low and high is greater than the maximum positive value of int data type (i.e., 231 – 1). The sum overflows to a negative value, and the value stays negative when divided by two. This causes an array index out of bounds with unpredictable results
#         mid = low + (high - low)//2
#
#         if array[mid] == x:
#             return mid
#
#         elif array[mid] < x:
#             low = mid + 1
#
#         else:
#             high = mid - 1
#
#     return -1
#
#
# array = list(map(int, input("Enter space-separated numbers: ").split()))
# x =int(input("Enter a num to find the index:"))
#
# result = binarySearch(array, x, 0, len(array)-1)
#
# if result != -1:
#     print("Element",x,"is present at index " + str(result))
# else:
#     print("Not found")


def rotate_array(nums, k):
    for i in range(0, k):
        temp = nums[0]  # Store the last element temporarily
        for j in range(0,len(nums)-1):
            nums[j] = nums[j +  1]
        nums[-1] = temp  # Move the last element to the first position
    print(nums)
nums=[1,2,3,4,5]
print(nums)
k=2
rotate_array(nums,k)
