# def quicksort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[0]
#     left = []
#     right = []
#     for i in arr[1:]:
#         if i < pivot:
#             right.append(i)
#         else:
#             left.append(i)
#     return quicksort(left) + [pivot] + quicksort(right)

# n = int(input("Enter the size of array: "))
# arr=[]
# for i in range (n):
#     i = int(input("Enter number: "))
#     arr.append(i)

# result = quicksort(arr)
# print("Sorted Array:", result)

# def quicksort(arr):
#     if len(arr)<=1:
#         return arr
#     pivot = arr[0]
#     left = []
#     right = []
#     for i in arr[1:]:
#         if i < pivot:
#             left.append(i)
#         else:
#             right.append(i)
#     return quicksort(left)+[pivot]+quicksort(right)     

# arr =[6,3,2,1]
# print ("",quicksort(arr))

# def quicksort(arr):
#     if len(arr)<=1:
#         return arr
#     Pivot = arr[0]
#     left = []
#     right = []
#     for i in range(1,len(arr)):
#         if arr[i] < Pivot:
#             left.append(arr[i])
#         else:
#             right.append(arr[i])
#     return quicksort(left)+[Pivot]+quicksort(right)

# n = int(input("Enter size of array: "))
# arr = []
# for i in range(n):
#     i = int(input("Enter your number: "))
#     arr.append(i)
# result = quicksort(arr)
# print("Sorted arr",result)                


# def quicksort(arr):
#     if (len(arr)) <= 1:
#         return arr
#     pivot = arr[0]
#     left = []
#     right = []
#     for i in range(1,len(arr)):
#         if arr[i] < pivot:
#             left.append(arr[i])
#         else:
#             right.append(arr[i])
#     return quicksort(left) + [pivot] +quicksort(right) 
# n = int(input("Enter size of arr: "))
# arr = []
# for i in range (n):
#     i = int(input("Enter number: "))
#     arr.append(i)
# print(quicksort(arr))

def quicksort(arr):
    if len(arr)<=1:
        return arr
    pivot = arr[0]
    left = []
    right = []
    for i in range (1,len(arr)):
        if arr[i] < pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quicksort(left)+[pivot]+quicksort(right)

n = int(input("Enter the size: "))
arr = []
for i in range (n):
    i = int(input("Enter element: "))
    arr.append(i)
print(quicksort(arr))                
