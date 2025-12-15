"""Implement a binary search tree (BST) and include methods for inserting nodes and searching for a value.
Instructions:
Implement a class Node that represents a node in the BST.
Implement a class BinarySearchTree that supports inserting nodes and searching for a value.
Write test cases to verify the implementation."""


#Implement a class Node that represents a node in the BST.
class Node:
    def __init__(self, value):
        self.value = value
        self.left  = None
        self.right = None

#Implement a class BinarySearchTree that supports inserting nodes and searching for a value.
class BinarySearchTree:
    def __init__(self):
        self.root = None
#implement insert method
    def insert(self, value):
        new_node = Node(value)

        # If tree is empty, new node becomes root
        if self.root is None:
            self.root = new_node
            return

        current = self.root
        #find spot for inserted value
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right
#implement search method
    def search(self, value):
        current = self.root
        #check to see if current node matches the search
        while current is not None:
            if current.value == value:
                return True
        #move to next mode
            elif value < current.value:
                current = current.left
            else:
                current = current.right

        return False

#testing

bst = BinarySearchTree()

bst.insert(10)
bst.insert(5)
bst.insert(15)

print(bst.search(10))
print(bst.search(5))
print(bst.search(42))


