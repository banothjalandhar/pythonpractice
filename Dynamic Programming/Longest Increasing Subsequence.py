# Iterative function to find the longest increasing subsequence of a given list
def findLIS(arr):
    # base case
    if not arr:
        return []

    # LIS[i] stores the longest increasing subsequence of sublist
    # `arr[0…i]` that ends with `arr[i]`
    LIS = [[] for _ in range(len(arr))]

    # LIS[0] denotes the longest increasing subsequence ending at `arr[0]`
    LIS[0].append(arr[0])

    # start from the second element in the list
    for i in range(1, len(arr)):

        # do for each element in sublist `arr[0…i-1]`
        for j in range(i):

            # find the longest increasing subsequence that ends with `arr[j]`
            # where `arr[j]` is less than the current element `arr[i]`

            if arr[j] < arr[i] and len(LIS[j]) > len(LIS[i]):
                LIS[i] = LIS[j].copy()

        # include `arr[i]` in `LIS[i]`
        LIS[i].append(arr[i])

    # `j` will store the index of LIS
    j = 0
    for i in range(len(arr)):
        if len(LIS[j]) < len(LIS[i]):
            j = i

    # print LIS
    print(LIS[j])


if __name__ == '__main__':
    arr = [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 16,17]
    findLIS(arr)


#segment tree is a tree
#fenwick is an array