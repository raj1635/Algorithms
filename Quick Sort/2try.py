def quick_sort(elements):
    if len(elements) <= 1:
        return elements
    pivot = elements[0]

    start_list = []
    end_list = []

    for i in range(1,len(elements)):
        if elements[i] <= pivot:
            start_list.append(elements[i])
        else:
            end_list.append(elements[i])
    return quick_sort(start_list) + [pivot] + quick_sort(end_list)


elements = [11, 9, 29, 7, 2, 15, 28]

print(quick_sort(elements))
