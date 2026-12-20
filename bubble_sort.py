arr = [50,40,20,25,19]
for i in range(len(arr)-1): 
    for j in range(len(arr)-i-1): # how many pass are complete i represent index and -1 prevent accessing an invalid next index
        if arr[j] > arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]
print("sorted array",arr)            

#Why the final -1?

#Because we compare arr[j] with arr[j+1].

#We must leave room for the next element. Otherwise, we could go outside the list's valid indexes.
# also After every pass, the largest unsorted element reaches its correct position at the end.


# if we want to array in decending order we use this program
arr = [50,40,20,25,19]
for i in range(len(arr)-1): 
    for j in range(len(arr)-i-1): # how many pass are complete i represent index and -1 prevent accessing an invalid next index
        if arr[j] < arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]
print("sorted array",arr)            
