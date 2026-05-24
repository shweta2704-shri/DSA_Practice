def binarySearch(array,target):
    low=0
    high=len(array)-1
    while low<=high :
        mid=(low+high)//2
        if array[mid]==target:
            return mid
        elif array[mid]<target:
            low=mid+1
        else:
            high=mid-1
    return -1            
array= [2,4,5,9,11,13,14,15,19,20,22,23,27,30,32,42,44,45,49,50,51,53,54,55,58,60,67,70,79, 89,87]
target =70
result =binarySearch(array,target)
if result==-1:
    print("Element not found")
else:
    print("Element found at:",result)    
