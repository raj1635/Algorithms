# what is quick sort? 
# why are use it?
# why it was exit?



def swap(a,b,arr):
    if a!=b:
        arr[a], arr[b] = arr[b], arr[a]

def partition(start_index,end_index,elements):
    pivot_index = start_index
    pivot = elements[pivot_index]
    high = end_index
    while start_index < end_index:
        while start_index <= high and elements[start_index] <= pivot:
            start_index += 1
        while elements[end_index] > pivot:
            end_index -= 1
        if start_index < end_index:
            swap(start_index,end_index,elements)
    swap(pivot_index,end_index,elements)
    return end_index

def quick_sort(a,b,arr):
    if a < b:
        pi = partition(a,b,arr)
        quick_sort(a,pi-1,arr)
        quick_sort(pi+1,b,arr)

if __name__ == "__main__":
    elements = [1,3,5,3,5,67,88,90,11]
    quick_sort(0,len(elements)-1,elements)
    print(elements)
