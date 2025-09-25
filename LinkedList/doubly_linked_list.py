# Node structure for a doubly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.previous = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Method to display the content of the list
    def PrintList(self):
        temp = self.head
        if temp is not None:
            print("The list contains:")
            while temp:
                print(temp.data)
                temp = temp.next
        else:
            print("The list is empty.")


# Test the code
# Create an empty LinkedList
MyList = LinkedList()

# Add first node
first = Node(10)
MyList.head = first

# Add second node
second = Node(20)
first.next = second
second.previous = first  # Linking previous of the node with first node

# Add third node
third = Node(30)
second.next = third
third.previous = second  # Linking previous of the node with second node

# Print the content of the list
MyList.PrintList()
