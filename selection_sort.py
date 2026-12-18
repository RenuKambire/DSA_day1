# Selection Sort
# Sort the list in ascending order.

arr = [9, 4, 7, 2, 5]

for i in range(len(arr)-1):
    min_index = i # we assume the first element is the smallest in the array

    for j in range(i+1, len(arr)): # i+1 is use because we already assume the first element will be smallest so compare with next element
        if arr[j] < arr[min_index]: # find the current element is smaller than the min_index element
            min_index = j

    arr[i], arr[min_index] = arr[min_index], arr[i] # swap the elements 

print("Selection sort array", arr)