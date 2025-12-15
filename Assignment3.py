'''Assignment 3
Implement a basic queue using Python's built-in list data structure. The queue should support standard operations like enqueue, dequeue, and checking if the queue is empty.
Instructions:
Implement a class      Queue with the following methods:
enqueue(item): Adds an item to the end of the queue.
dequeue(): Removes and returns the item at the front of the queue. If the queue is empty, it should raise an exception.
is_empty(): Returns True if the queue is empty, False otherwise.
size(): Returns the number of items in the queue.
Write a few test cases to demonstrate the functionality of the queue.'''

# Create a class called queue
class queue:
    def __init__(self):
        #use this to store elements inside queue within a list

        self.items = []

    def enqueue(self, item):
        # this adds item at the tail of queue

        self.items.append(item)

    def dequeue(self):
        #remove item from front of queue
        if self.is_empty():
            raise Exception('Queue is empty')
        #this will remove first item from queue

        return self.items.pop(0)

    def is_empty(self):
        #check if list is empty
        return len(self.items) == 0

    def size(self):
        #check length of the queue
        return len(self.items)

queue = queue()
print('Is the queue empty: ', queue.is_empty())
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

print("Is the queue empty: ", queue.is_empty())
print("Size of queue: ", queue.size())

print("Dequeue Items: ", queue.dequeue())
print("Size of queue: ", queue.size())




