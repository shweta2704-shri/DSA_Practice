def Card(arr):
    max =float('-inf')
    secondmax=float('-inf')
    for i in range(len(arr)):
        if arr[i]>max:
            secondmax=max
            max=arr[i]
            
        elif arr[i] > secondmax and arr[i] != max:
            secondmax = arr[i]

    return (max+secondmax)

array=[7,9,-3,8,-6,-7,8,9,10]
print(Card(array))