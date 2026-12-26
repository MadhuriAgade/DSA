# def BubbleSort(arr):
#     n = len(arr)
#     for i in range (n):
#         swapped = True
#         for j in range(0,n-i-1):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#                 swapped = True
#         if not swapped:
#             break
#     return arr

# arr = []
# n = int(input("Enter number of elements: "))

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)
# arr = BubbleSort(arr)

# print("Sorted Array:",arr)


def Binary_Search(arr,key):
    low = 0
    high = len(arr)-1

    while low <= high:
        mid = (low+high)//2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid+1
        else:
            high = mid-1
    return -1

arr = []
n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

arr.sort()
print("Sorted Array:",arr)
key = int(input("Enter element to search: "))
result = Binary_Search(arr,key)

if result != -1:
    print("Element found at position:",result+1)

else:
    print("Element not found")

    