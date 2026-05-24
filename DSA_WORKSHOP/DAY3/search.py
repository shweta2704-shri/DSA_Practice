# def linearSearch(array, target):
#     for i in range(0, len(array)):
#         if array[i] == target:
#             return i
#     return -1

# array =[1,2,3,4,5,6,1,8]
# target =7
# result=linearSearch(array,target)
# if result == -1:
#     print("Element not found in the array")
# else:
#     print("Element found at index:", result)

#--------------------------------------------------------------------------------#
#removing spaces from a string
# 1. rstrip() - removes spaces from the left side of the string
# 2. lstrip() - removes spaces from the right side of the string    
# 3. strip() - removes spaces from both sides of the string

city=input("Enter the name of the city: ")
scity=city.strip()
if scity == "New York":
    print("Welcome to New York!")
elif scity == "Los Angeles":
    print("Welcome to Los Angeles!")
elif scity == "Chicago":
    print("Welcome to Chicago!")    
else:
    print("Welcome to", scity)            