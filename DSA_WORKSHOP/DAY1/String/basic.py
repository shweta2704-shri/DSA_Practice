# name ="ShwetaShrivastava"
# print(name[0])
# print(name[1])
# print(name[-1])
# print(name[0:5])
# print(name[1:])
# print(name[:5])
# print(name[:])
# print(name[1:8:2])
# print(name[: :-1])


# s="Python are High Level Programming Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())

#------------------------------------------------------------------
# name ="Shweta"
# sal = 500000
# age =21
# print("{} sal is {} age is {}" .format(name,sal,age))
# print("{0} sal is {1} age is {2}".format(name,sal,age))
# print("{x} sal is {y} age is{z}".format(x=name,y=sal,z=age))
# A=1
# print(f"{A} is a good boy")

#=================Slicing===================#

# name="ShwetaShrivastava"
# for i in name:
#     print(i)


# name = input("Enter name:")
# newname=" "
# N=len(name)
# for i in name:
#  if i not in newname:
#   newname += i
# print(newname)

#Reverse

# for i in range(N-1,-1,-1):
#     newname +=name[i]
# print(newname)

#Palindrome 

# name="racecar"
# newname=" "
# N=len(name)
# print(name)
# for i in range(N-1,-1,-1):
#   newname +=name[i]
# print(newname)  
# if name == newname:
#   print ("It is a palindrome")  
# else :
#   print ("It is not a palindrome")

#--------------------------------------------------------------------------------------#   

#Anagram
string1 = "silent"
string2 = "listen"
 





#------------------------------------------------------------
# vowels =['a' , 'e' , 'i' , 'o' , 'u']
# name ="hello"
# cons =0
# vow =0
# for i in name:
#     if i in vowels:
#         vow +=1
#     else:
#         con+=1
# print("Consonant=",cons) 
# print("Vowels",vow)       


#-----------------------------------------------------------------------------------

#count words in a string
# str= "This is a sentence"
# word=0
# space=0
# for i in str:
#     if i == " " :
#        
#    
#        space+=1
#         word=space-1
# print(word)
# print(space)       


# ------------------------------------------------
# password =input("Enter the message here: ")
# char=0
# space=0
# specialchar =['!','@','#','$','%','^','&','*','(',')','?',',','/','<','>']
# for i in password:
#     if i  in specialchar:
#         char+=1
#     if i == " ":
#         space+=1

# print(char)
# print(space)


#--------------------------------------------------------------------------------#
#write a program to convert the 1st letter of each word to uppercase

# str=input("Enter the statement : ")
# print(str.title())
    
#--------------------------------------------------------------------------------#
#==============BLINK=======================#
# str=input("Enter here:")
# print(str.isalnum())    
# print(str.isalpha())
# print(str.isdigit())
# print(str.islower())
# print(str.isupper())
# print(str.istitle())
# print(''.istitle())   
# print(''.isspace())
# print("HELLO".startswith("He"))
# print("Hello".endswith("lo"))

#---------------------------------------------------------------------------------
# print("ShwetaShrivastava".find("a"))
# print("SHweta SHrivastava".index("r"))
# print("shweta".count("a"))

#---------------------------------------------------------------------------------
# for i in range(1,4):
#     for j in range(1,4):
#         print(i,end ="                 ")

#     print()  

#------------------------------------------------------------------------------
# n=int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,n+1):
#           print(chr(64+i),end=" ")
#      print()

#_---------------------------------------------------------------------------------
# n=int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,1+i):
#           print("*",end=" ")
#      print()

#----------------------------------------------------------------------------------
# n=int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,n+2-i):
#           print(chr(64+j),end=" ")
#      print()

#----------------------------------------------------------------------------------
# import time
# n=int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#      print(" "*(n-1),end=" ")
#      for j in range(1,i+1):
#           time.sleep(3)
#           print("*",end=" ")
#      print()

#----------------------------------------------------------------------------------
# input-[1,2,3,4]   output-[24,12,8,6]

# list1 =[1, 2, 3, 4]
# list2 =[]
# for i in range(0, 4):
#     list2+=






            




