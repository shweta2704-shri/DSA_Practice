# list1=[1,2,3]
# list2=[2,3,4]
# list3=[3,4,5]
# for i in list1:
#     if i in list2 and i in list3:
#       print(i)

mylist=[]
N = int(input("Enter the value of N:"))
for i in range(N) :
    val =int(input("Enter the value:"))
    mylist.append(val)
# print(len(mylist))
sum=0  
for i in range(len(mylist)-1):
    if i+1 in range(len(mylist)):
        sum +=abs(mylist[i]-mylist[i+1])  

print (sum)        