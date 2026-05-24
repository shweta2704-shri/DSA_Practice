#data structure are different ways to organizing data  on a computer so that it can be used efficiently.
#where data structure is used?
#1. databases
#2. operating system
#3. compiler
#4. web browser
#5. social media
#6. gaming
#-------------------------------------------------------------------------------#
#where dsa is applicable?
#middle level programming

#-------------------------------------------------------------------------------#
#BIG O - O(1) - IT IS  a complexity that is going to be less or equal to O(1) regardless of the size of the input data set. It is also known as constant time complexity.
#O(n) - linear time complexity
#O(n^2) - quadratic time complexity
#BIG - OMEga - OMEga(1) - It is a complexity that is going to be greater than or equal to O(1) regardless of the size of the input data set. It is also known as constant time complexity.
#OMEga(n) - linear time complexity
#OMEga(n^2) - quadratic time complexity     
#BIg theta - O(n log n) - It is a complexity that is going to be less than or equal to O(n log n) regardless of the size of the input data set. It is also known as logarithmic time complexity.

#-------------------------------------------------------------------------------#

# arr = [1,2,3,4,5]
# arr[0] #it takes constant time to access first element

#-------------------------------------------------------------------------------#
#o(N) - linear time complexity
# arr = [1,2,3,4,5]
# for i in arr:
#     print(i) #it takes linear time to access all the elements in the array

#-------------------------------------------------------------------------------#

#O(log n) - logarithmic time complexity
# arr = [1,2,3,4,5] 
# for i in range(0, len(arr), 2):
#     print(arr[i]) #it takes logarithmic time to access all the elements in the array        

#-------------------------------------------------------------------------------#

#O(N^2) - quadratic time complexity (lOOKING AT THE EVERY INDEX IN THE ARRAY TWICE)
# arr = [1,2,3,4,5]
# for i in arr:
#     for j in arr:
#         print(i,j) #it takes quadratic time to access all the elements in the array

#-------------------------------------------------------------------------------#



#O(2^n) - exponential time complexity
# def fibonacci(n):
#     if n <= 1:
#         return n
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)

#-------------------------------------------------------------------------------#


# def findBiggestNumber(samplearray):
#     biggestNumber = samplearray[0]  #=====================> O(1) - constant time complexity
#     for i in range(1, len(samplearray)):  #=====================> O(n) - linear time complexity
#         if samplearray[i] > biggestNumber:  #=====================> O(1) - constant time complexity 
#             biggestNumber = samplearray[i]      #=====================> O(1) - constant time complexity
#     print(biggestNumber)         #=====================> O(1) - constant time complexity

# samplearray = [8, 9, 3, 1, 5]     #======================> O(1) - constant time complexity
# findBiggestNumber(samplearray)            #=====================> O(n) - linear time complexity

#--------------------------------------------------------------------------------#     
                      