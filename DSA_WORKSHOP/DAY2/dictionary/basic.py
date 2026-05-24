# mydict = {
# 101: "prashant",
# 102: "ashish",
# "103": "mohini",
# "104": "trivani",
# 101:"ashish",
# 104:"ashish"

# }
# # print(mydict)

#with the help of key print value
# a= mydict[102]
# print(a)

#we will replace old value  by new value
# mydict[102]="peter"
# print(mydict)

#only print keys x=0,1
# for x in mydict:
#    print(x)

#only print values
# for x in mydict.values():
#     print(x)

#printing key and values both
# for x,y in mydict.items():
#     print(x,y)

#adding a new key :value pair 
# mydict["mobile_no"]=9028492844
# print(mydict) 


# mydict.pop(101)
# print(mydict)

# a={(1,2):1,(2,3):2,(4,5):3}
# print(a[4,5])

# arr ={}
# arr[1]=1
# arr['1']=2
# arr[1] += 1
# sum =0
# for k in arr:
#     sum += arr[k]
# print(sum)    

#------------------------------------------------------------------------------#+

# my_dict ={}
# my_dict [1] =1
# my_dict ['1'] =2
# my_dict [1.0] =4
# print(my_dict)
# sum=0
# for k in my_dict:
#     sum  += my_dict[k]
# print(sum)

#------------------------------------------------------------------------------#+
# my_dict ={}
# my_dict[(1,2,4)] =8
# my_dict[(4,2,1)] =10
# my_dict[(1,2)] =12
# sum=0
# for k in my_dict:
#   sum+= my_dict[k]
# print(sum)
# print(my_dict)  

#------------------------------------------------------------------------------#
# box ={}
# jars ={}
# crates ={}
# box['biscuits']=1
# box['cake'] =3
# jars['jam'] =4
# crates['box'] =box
# crates['jars'] =jars
# print(len(crates[box]))

#------------------------------------------------------------------------------#
# dict ={'c':97,'a':96,'b':98}
# for _ in sorted(dict):
#     print(dict[_])

#------------------------------------------------------------------------------#
# rec={"Name": "python" , "Age":"20"}
# r =rec.copy()
# print(id(r)==id(rec))
# print(id(r))
# print(id(rec))  

#------------------------------------------------------------------------------#
# rec ={"Name": "python" , "Age":"20"}
# id1 = id(rec)
# print(id1)
# del rec
# rec ={"Name": "python" , "Age":"20"}
# id2 = id(rec)
# print(id2)
# print(id1==id2)

#------------------------------------------------------------------------------#
#find the key with the maximum value in the dictionary
# dict={"A":50,"B":40,"C":60}
# for i in dict:
#     if dict[i] == max(dict.values()):
#         print(i) 
# 
#------------------------------------------------------------------------------#
#find the key with the minimum value in the dictionary
# dict={"A":50,"B":40,"C":60}
# for i in dict:
#      if dict[i] == min(dict.values()):
#         print(i) 

#------------------------------------------------------------------------------#
#count frequency of elements in a list and store it in a dictionary and print key in double quotes and value in single quotes
# list=[1,2,2,3,4,3,5]
# dic={}
# for i in list:
#     if i in dic:
#         dic[i] += 1
#     else:
#         dic[i] = 1

# for key, value in dic.items():
#     print(f'"{key}": {value}')

#------------------------------------------------------------------------------#
#Reverse number


# num = 123 
# a= num % 10
# num =num // 10
# b= num % 10 
# c= num // 10
# rev =a*100 + b*10 + c*1
# print(rev)
#------------------------------------------------------------------------------#
# num = "123456"

# reverse_num = num[::-1]

# print(reverse_num)
#------------------------------------------------------------------------------#
# Amount =int(input("Enter the amount:"))
# print(" 100 notes:",Amount//100    )
# print(" 50 notes:",(Amount%100)//50    )
# print(" 20 notes:",((Amount%100)%50)//20    )                       
# print(" 10 notes:",(((Amount%100)%50)%20)//10    )
# print(" 5 notes:",((((Amount%100)%50)%20)%10)//5    )
# print(" 1 notes:",((((Amount%100)%50)%20)%10)%5   ) 
