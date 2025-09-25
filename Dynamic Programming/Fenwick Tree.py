from typing import List

class BIT :

    def __init__ (self, arr : List[int]) :
        # The number of nodes in a binary indexed tree 
        # is 1 more than the elements in the array
        self.bit = [0] * (len(arr) + 1) # list to store the binary indexed tree
        for i in range (len(arr)) :
            # Create the binary indexed tree array (bit) from the array elements
            # We fill the binary indexed from index 1
            self.Add (i+1, arr[i])

    # Find the sum of elements from the beginning upto right.
    def Sum (self, index : int) -> int :
        _sum = 0
        while (index > 0) :
            _sum += self.bit[index]
            index = index - (index & (-index))
        return _sum

    # Find the sum of array elements from left upto right.
    def Range_Sum (self, left : int, right : int) -> int :
        return self.Sum (right + 1) - self. Sum (left)

    # Update the binary index tree element(s) at index
    def Add (self, index : int, delta : int) :
        while (index < len(self.bit)) :
            self.bit[index] += delta
            index = index + (index & (-index))

    def Print_BIT (self) :
        print("\nBinary Indexed Tree array ... ")
        print(str(self.bit))

def main() :

    arr = [ 4, -5, 7, 1, -1, 2, 3, 4, -2, 6, 5, -3, 8, -6, 10 ]

    print("Array")
    print(arr)

    b = BIT(arr)
    b.Print_BIT()

    print("\n\nSum of first (14) " + str(b.Sum (14)))
    print("Sum of first (2) " + str(b.Sum (2)))
    print("Sum of first (1) " + str(b.Sum (1)))
    print("\nRange Sum : (0...4) " + str(b.Range_Sum (0, 4)))
    print("Range Sum : (4...5) " + str(b.Range_Sum (4, 5)))
    print("Range Sum : (1...2) " + str(b.Range_Sum (1, 2)))
    print("Range Sum : (5...5) " + str(b.Range_Sum (5, 5)))
    print("Range Sum : (5...7) " + str(b.Range_Sum (5, 7)))

    pos = 5
    delta = 2
    print("\nAdding 2 to element at position 5 in array")
    arr[pos-1] = arr[pos-1] + delta
    print("Updating the binary indexed tree .. ")
    b.Add(pos, delta)

    print("Array")
    print(arr)
    b.Print_BIT()
    print("\nSum of first (14) " + str(b.Sum (14)))

if __name__ == "__main__" :
    main()
