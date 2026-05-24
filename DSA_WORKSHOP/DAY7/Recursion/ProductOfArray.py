def ProductOfArray(arr):
    if len(arr) ==0:
        return 1
    return arr[0] * ProductOfArray(arr[1:])
print(ProductOfArray([1,2,3]))
print(ProductOfArray([1,2,3,10]))
