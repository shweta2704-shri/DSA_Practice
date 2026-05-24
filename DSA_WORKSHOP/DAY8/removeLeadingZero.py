def removeLeadingZero(arr):
    for i in range(0,len(arr)-1):
        if arr[i]!=0:
            return arr[i:]
        
array =[0,0,1,0,2,3,4]
print(removeLeadingZero(array))
    

            