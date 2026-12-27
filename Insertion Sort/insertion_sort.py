def insertion_sort(elements):
    for i in range(1,len(elements)):
        key = elements[i]
        j = i -1
        while j >= 0 and key < elements[j]:
            elements[j+1] = elements[j]
            j-=1
        elements[j+1] = key
        

              
if __name__ == "__main__":
    elements =[11,0,4,6,9,3,65,7,88]
    insertion_sort(elements)
    print(elements)
    
