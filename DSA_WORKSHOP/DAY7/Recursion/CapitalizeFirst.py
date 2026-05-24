def CapitalizeFirst(arr):
    result=[]
    if len(arr)==0:
        return result
    
    result.append(arr[0][0].upper() + arr[0][1:])
    return result + CapitalizeFirst(arr[1:])

print(CapitalizeFirst(['car','taco','banana']))
