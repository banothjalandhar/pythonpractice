# Structure to store information of a suffix
class Suffix:
    def __init__(self, index, suff):
        self.index = index
        self.suff = suff


# A comparison function used by sort() to compare two suffixes
def suffix_cmp(a, b):
    return (a.suff > b.suff) - (a.suff < b.suff)


# This is the main function that takes a string 'txt' of size n as an
# argument, builds and returns the suffix array for the given string
def build_suffix_array(txt):
    n = len(txt)
    suffixes = [Suffix(0, '')] * n

    # Store suffixes and their indexes in an array of structures.
    # The structure is needed to sort the suffixes alphabetically
    # and maintain their old indexes while sorting
    for i in range(n):
        suffixes[i] = Suffix(i, txt[i:])

    # Sort the suffixes using the comparison function defined above
    suffixes.sort(key=lambda x: x.suff)

    # Store indexes of all sorted suffixes in the suffix array
    suffix_arr = [0] * n
    for i in range(n):
        suffix_arr[i] = suffixes[i].index

    # Return the suffix array
    return suffix_arr


# A utility function to print an array of given size
def print_arr(arr):
    n = len(arr)
    for i in range(n):
        print(arr[i], end=' ')
    print()


# Driver program to test above functions
txt = "Rudra"
suffix_arr = build_suffix_array(txt)
print("Following is the suffix array for", txt)
print_arr(suffix_arr)
