def bubble_sort(numbers):
    size = len(numbers)
    
    for i in range(size-1):
        swapped = False
        for j in range(size-i-1):
            if numbers[j] > numbers[j+1]:
                numbers[j],numbers[j+1] = numbers[j+1],numbers[j]
                swapped = True
        if not swapped:
            break
if __name__== "__main__":
    nums = [1,2,5,77,99,60,36,3,5,222]
    bubble_sort(nums)
    print(nums)