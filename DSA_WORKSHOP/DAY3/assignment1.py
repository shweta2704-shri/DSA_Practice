#maximum consecutive number
# nums = [1,1,0,1,1,1,0,1,1,1,1]
# max_count = 0
# current_count = 0
# for num in nums:
#     if num == 1:
#         current_count += 1
#         max_count = max(max_count, current_count)
#     else:
#         current_count = 0
# print(max_count)

#count substring in a string
# str="abababab"
# str1= "ab"
# count =str.count(str1)
# print(count)

#####using loop

# str="abababab"
# str1= "ab"
# count =0
# for i in range(len(str) - len(str1)+1):
#     if str[i:i+len(str)] == str1:
#         count +=1
         
# print("Occurrences:" , count)  

#input = aaabbbbccceeeee
# output = a3b4c3e5
# ----------------------------------------------------#
# name = 'aaabbbbccceeeee'    
# newname ={}
# for i in range(len(name)):
#     key = name[i]
#     count =0
#     for j in range(len(name)):
#         if key == name[j]:
#             count+=1
#     newname[key] =count
# print(newname)
# for i,j in newname.items():
#     print(i,j,sep='',end='')            
#-----------------------------------------------------#
# salary =int(input("Enter the salary: "))
# rating = int(input('Enter your performance appraisal rating :'))
# increment =0
# if rating >=1 and rating<=3:
#     increment =salary*10/100
# elif rating>=3.1 and rating<=4:
#     increment =salary*30/100    
# elif rating>=4.1 and rating<=5: 
#     increment =salary*40/100 





 #-----------------------------------------------------#
# basicSalary =20000
# so we have to calculate the HRA od basicSalary =20%
# TA of =30%
# DA of =45%
# calculate GrossSalary=?        

# salary=20000
# HRA=(20/100)*salary
# TA=(30/100)*salary
# DA=(45/100)*salary
# gross=salary+HRA+TA+DA
# print("Gross Salary:",gross)

#-----------------------------------------------------#