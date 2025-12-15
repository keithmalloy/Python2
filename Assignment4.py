"""Implement a class     DequeQueue with the following methods:
enqueue(item): Adds an item to the end of the queue.
dequeue(): Removes and returns the item at the front of the queue. If the queue is empty, it should raise an exception.
is_empty(): Returns True if the queue is empty, False otherwise.
size(): Returns the number of items in the queue.
Write a few test cases to demonstrate the functionality of the queue."""

from collections import deque


class DequeQueue:


        def __init__(self):
    # this starts a deque

            self.queue = deque()


        def enqueue(self, item):
    # this adds item at the tail of deque

            self.queue.append(item)


        def dequeue(self):
    # remove item from front of queue
            if self.is_empty():
                raise Exception('Queue is empty')
    # this will remove first item from queue

            return self.queue.popleft()


        def is_empty(self):
    # check if list is empty
            return len(self.queue) == 0


        def size(self):
        # check length of the queue
            return len(self.queue)

queue = DequeQueue()
print(queue.is_empty())
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

print(queue.is_empty())
print(queue.size())

print(queue.dequeue())
print(queue.size())