# mylist=[44,22,77,0,9,88]
# for i in mylist:
#     print(i)

list1=[0,1,4,0,2,5]
# list1.remove(0)
# list1.remove(0)
# list1.append('0')
# list1.append('0')
# print(list1)

# for i in list1:
#     if i==0:
#         list1.remove(i)
#         list1.append(i)
# print(list1)

#Find the second largest element

# list1=[7,3,9,2,8]
# list1.sort()
# print(list1[-2])

#mcq error is coming because there no space for 60
# a=[1,2,3,4,5,6,7,8,9]
# a[::2]=10,20,30,40,50,60
# print(a)

# a=[1,2,3,4,5]
# print(a[3:0:-1])

# arr =[[1,2,3,4],
#       [4,5,6,7],
#       [8,9,10,11],
#       [12,13,14,15]]
# for i in range(0,4):
#     print(arr[i].pop())

fruit_list1 =['Apple',"Berry",'Cherry','Papaya']
fruit_list2 = fruit_list1
fruit_list3 = fruit_list1[:]
fruit_list2[0] ='Guava'
fruit_list3[1] ='Kiwi'

sum=0
for ls in (fruit_list1 , fruit_list2, fruit_list3):
    if ls[0] == 'Guava' :
         sum += 1
    if ls[1] == 'Kiwi' :
         sum +=20
print(sum)              