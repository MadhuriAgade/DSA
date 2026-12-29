# def binary_search(arr,target):
#     low = 0
#     high = len(arr)-1

#     while low <= high:
#         mid = (low+high)//2

#         if arr[mid]==target:
#             return mid
#         elif arr[mid]<target:
#             low = mid+1
#         else:
#             high = mid -1
#     return -1        

# numbers = [5,9,17,23,25,45,59,63,71,89]
# print(binary_search(numbers,59))

# def BinarySearch(arr,key):
#     low = 0
#     high = (len(arr)) -1
#     while low < high:
#         mid = (low+high)//2
#         if arr[mid] == key:
#             return mid
#         elif [mid] < key:
#             low = mid+1
#         else:
#             high = mid-1
#     return -1
# arr = [10,20,30,40,50,60,70,80]
# print(BinarySearch(arr,40))            

# def Binary(num,key):
#     low = 0
#     high = (len(num))-1
#     while low < high:
#         mid = (low+high)//2
#         if num[mid] == key:
#             return mid
#         elif num[mid] < key:
#             low = mid +1
#         else:
#             high = mid -1
#     return -1
# num = [1,2,3,4,5,6,7,8]
# print(Binary(num,2))           

# def Binaryy(num,target):
#     low = 0
#     high = (len(num))-1
#     while low <= high:
#         mid = (low + high)//2
#         if num[mid]==target:
#             return mid
#         elif num[mid] < target:
#             low = mid + 1
#         else:
#             high = mid -1
#     return -1
# num =[1,2,3,4,5,6,7,8]
# print(Binaryy(num,8))            


# def Binary(num,target):
#     low = 0
#     high = len(num)
#     while low <= high:
#         mid = (low+high)//2
#         if num[mid]==target:
#             return mid
#         elif num[mid] < target:
#             low= mid+1
#         else:
#             high = mid-1
#     return num
# num = [1,3,5,7,9]
# print(Binary(num,5))        
    
# def Bubble_Sort(num):
#     for i in range(len(num)):
#         for j in range(len(num)-i-1):
#             if num[j] > num[j+1]:
#                 num[j],num[j+1] = num[j+1],num[j]

# def Binary_Search(num,target):
#     low = 0
#     high = len(num)-1

#     while low <= high:
#         mid = (low+high)//2
#         if num[mid] == target:
#             return mid
#         elif num[mid] < target:
#             low = mid+1
#         else:
#             high = mid-1
#     return -1

# num = []
# n = int(input("Enter number of elements: "))

# for i in range(n):
#     a = int(input("Enter element: "))
#     num.append(a)
# Bubble_Sort(num)
# print("Sorted Array:",num)
# target = int(input("Enter element to search: "))
# print("Position:",Binary_Search(num,target))



def binary_search(num,key):
    
