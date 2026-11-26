

# sort an array 

arr=[9,3,4,5,8]

n =len(arr)

for i in range(n):
  for j in range(n-1):
    if arr[j]>arr[j+1]:
      arr[j],arr[j+1]= arr[j+1],arr[j]
      
print(arr)