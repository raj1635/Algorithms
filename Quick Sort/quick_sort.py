def swap(a,b,arr):
    if a != b:
        tem = arr[a]
        arr[a] =arr[b]
        arr[b] = tem

def quick_sort(element,start,end):
    if start < end:
        pi = partition(element,start,end)
        quick_sort(element,start,pi-1)
        quick_sort(element,pi+1,end)

def partition(element,start,end):
    pivot_index = start
    pivot =element[pivot_index]

    while start < end:
        while start < end and element[start] <= pivot:
            start +=1
        while start <= end and element[end] > pivot:
            end -=1
        if start < end:
            swap(start,end,element)
    
    swap(pivot_index,end,element)
    
    return end

if __name__ == '__main__':
    elements = [11,9,29,7,2,15,28]
    # elements = ["mona", "dhaval", "aamir", "tina", "chang"]
    quick_sort(elements, 0, len(elements)-1)
    print(elements)
