"""Explain the Merge Sort algorithm and demonstrate its implementation in Python to sort
 a list of strings in alphabetical order.
 Give an example"""

def merge_sort(list_of_strings):
    if len(list_of_strings) <=1:
        return list_of_strings

    #separate list into sections

    middle = len(list_of_strings) // 2
    left_section = merge_sort(list_of_strings[:middle])
    right_section = merge_sort(list_of_strings[middle:])

    # Merge the sorted sections
    sorted_list = []
    i = j = 0

    while i < len(left_section) and j < len(right_section):
        if left_section[i] < right_section[j]:
            sorted_list.append(left_section[i])
            i += 1
        else:
            sorted_list.append(right_section[j])
            j += 1

    # Add any remaining elements
    sorted_list.extend(left_section[i:])
    sorted_list.extend(right_section[j:])

    return sorted_list

names = ["Harold", "Frances", "Bernice", "Zelda", "Agatha"]

sorted_list = merge_sort(names)
print("Names in alphabetical order: ",sorted_list)


