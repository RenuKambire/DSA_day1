# it is when the values are duplicate and multiple occurance
arr = [10, 20, 30, 20, 40, 20]
target = 20
found = False
for i in range(len(arr)):
  if arr[i] == target:
    print("Element is found",i)
    found = True 
else:
    if found == False:
      print("Element is not found")

# get the input from the user and search the value 
arr = []

# Taking 5 numbers
for i in range(5):
    num = int(input("Enter number: "))
    arr.append(num)

target = int(input("Enter number to search: "))

for i in range(len(arr)):
    if arr[i] == target:
        print("Element found at index:", i)
        break
else:
    print("Element not found")      