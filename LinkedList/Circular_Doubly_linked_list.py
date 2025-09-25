# Node structure of doubly circular linked list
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
            while True:
                print(temp.data)
                temp = temp.next
                if temp == self.head:
                    break
        else:
            print("The list is empty.")


# Test the code
# Create an empty LinkedList
MyList = LinkedList()

# Add first node
first = Node(10)
MyList.head = first
first.next = first  # Linking with head node
first.previous = first  # Linking previous of the node with head

# Add second node
second = Node(20)
first.next = second  # Linking with first node
second.next = first  # Linking next of the node with head
second.previous = first  # Linking previous of the node with first node

# Add third node
third = Node(30)
second.next = third  # Linking with second node
third.next = first  # Linking next of the node with head
third.previous = second  # Linking previous of the node with second node

# Print the content of the list
MyList.PrintList()
