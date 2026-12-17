arr = [10, 20, 30, 40, 50, 60, 70]
num = int(input("Enter your search no"))
low = 0
high = 6
Found = False
while low <= high: # to check the no from low to high every no 
   mid = (low + high) // 2 # to calculate the middle element to search the no
   if arr[mid] == num:
     print("number is found",mid)
     Found = True
     break
   elif  arr[mid] < num:# if target is greater use this condtion
     low = mid + 1
   else:
     high = mid - 1 # if target is smaller use this condition
  
if Found == False:
  print("element is not found")