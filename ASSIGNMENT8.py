'''Assignment 8
What is the time complexity of the Quick Sort algorithm, and how would you implement it in Python?
Give an example'''

def quick_sort(array):
    # check if list is already sorted
    if len(array) <= 1:
        return array

    leader = array[len(array)//2]
    left = [x for x in array if x < leader]
    middle = [x for x in array if x == leader]
    right = [x for x in array if x > leader]

    return quick_sort(left) + middle + quick_sort(right)

numbers = [10,7,8,5,1]
sorted_list = quick_sort(numbers)
print("sorted list: ",sorted_list)