'''Binary Search Exercise
When I try to find number 5 in below list using binary search, it doesn't work and returns me -1 index. Why is that?

numbers = [1,4,6,9,10,5,7]
'''
'''
numbers = [1,4,6,9,10,5,7]
number_to_find = 5
sort_list = sorted(numbers)

def Binary_search(sort_list,number_to_find):
    left_index = 0
    right_index = len(sort_list)-1
    mid_index = 0

    while left_index <= right_index:
        mid_index = (left_index + right_index) //2
        mid_number = sort_list[mid_index]

        if mid_number == number_to_find:
            return mid_index

        if mid_number < number_to_find:
            left_index = mid_index + 1
        else:
            right_index = mid_index - 1
            
    return -1

index = Binary_search(sort_list,number_to_find)
print(index)'''

'''
Find index of all the occurances of a number from sorted list

numbers = [1,4,6,9,11,15,15,15,17,21,34,34,56]
number_to_find = 15  
This should return 5,6,7 as indices containing number 15 in the array'''



numbers = [1,4,6,9,11,15,15,15,17,21,34,34,56]

number_to_find = 15  

def binary_search(numbers,number_to_find):
    left_index = 0
    right_index = len(numbers) -1
    result = []

    while left_index <= right_index:
        mid_index = (left_index+right_index) //2

        if numbers[mid_index] == number_to_find:
            result.append(mid_index)

            i = mid_index - 1
            while i >= 0 and numbers[i] == number_to_find:
                result.append(i)
                i -= 1
            i = mid_index + 1
            while i < len(numbers) and numbers[i] == number_to_find:
                result.append(i)
                i+=1
            return sorted(result)
        elif numbers[mid_index] < number_to_find:
            left_index = mid_index + 1
        else:
            right_index = mid_index -1
    return result
index = binary_search(numbers, number_to_find)

print("Indices:", index)