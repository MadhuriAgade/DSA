def Partition(arr,low,high):
    Pivot = arr[low]
    i = low
    j = high
    while i<j:
        while i<= high and arr[i]<=Pivot:
            i+=1
        while arr[j]>Pivot:
            j-=1
        if i<j:
            arr[i],arr[j] = arr[j],arr[i]
    arr[low],arr[j] = arr[j],arr[low]
    return j

def QuickSort(arr,low,high):
    if low<high:
        p = Partition(arr,low,high)
        QuickSort(arr,low,p-1)
        QuickSort(arr,p+1,high)

arr = []
n= int(input("Enter number of elements: "))
for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)
QuickSort(arr,0,len(arr)-1)
print("Sorted Array:",arr)
