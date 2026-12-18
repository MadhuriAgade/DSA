arr = [10,20,30,40,50,60]
key = 40
for i in range(len(arr)):
    if arr[i] == key:
        print("Element found at index",i)
        break
else:
    print("Element not found")