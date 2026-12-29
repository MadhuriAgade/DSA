# def Bubble(arr):
#     n = len(arr)
#     for i in range(n):
#         swapped = False
#         for j in range(0,n-i-1):
#             if arr[j] > arr [j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#                 swapped = True
#         if not swapped:
#             break
#     return arr    
# arr=[9,8,7,6,5,4,3,2,1]     
# print(Bubble(arr))           


# def Bubble(arr):
#     n = len(arr)
#     for i in range (n):
#         swapped = True
#         for j in range(0,n-i-1):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1] = arr[j+1],arr[j]
#                 swapped = True
#         if not swapped:
#             break
#     return arr
# arr = [40,54,20,41,12]
# print(Bubble(arr))            



# def BubbleSort(num):
#     n = len(num)
#     for i in range (n):
#         swapped = False
#         for j in range (0,n-i-1):
#             if num[j]>num[j+1]:
#                 num[j],num[j+1] = num[j+1],num[j]
#                 swapped = True
#         if not swapped:
#             break
#     return num
# num = [23,21,45,62,78,91,20]
# print(BubbleSort(num))            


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































