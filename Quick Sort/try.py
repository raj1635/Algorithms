elements = [11,9,29,7,2,15,28]

pivot_index = elements[0]
start = pivot_index
end = len(elements)
start_list =[]
end_list = []
for i in range(end):
    if elements[i] < pivot_index:
        start_list.append(elements[i])
for i in range(end):
    if elements[i] > pivot_index:
        end_list.append(elements[i])


new_list = sorted(start_list) +[pivot_index]+ sorted(end_list)

print(new_list)