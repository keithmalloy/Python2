class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def reverse_recursive(head):
    if head is None or head.next is None:
        return head

    new_head = reverse_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head

# Build the list
n1 = Node("Radiohead")
n2 = Node("Interpol")
n3 = Node("The Cure")
n4 = Node("The Smiths")
n5 = Node("Taylor Swift")

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5


head = n1

# Print original list
print("Five best bands from best to worst:")
current = head
while current:
    print(current.data)
    current = current.next

print("") #just to separate lists in output
# Reverse recursively
head = reverse_recursive(head)

# Print reversed list
print("Five best bands from worst to best:")
current = head
while current:
    print(current.data)
    current = current.next
