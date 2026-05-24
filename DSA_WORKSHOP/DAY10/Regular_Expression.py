# import re #module for performing regular expression 
# count =0 #count the number of matching found
# pattern =re.compile("function")


# matcher =pattern.finditer("A function in python is defined by a def statement python . The general syntax looks like this:def function name statements,i.e. the function body .The parameter python list consists of none or more parameters:")
# for i in matcher :
#     count+=1
#     print(i.start(),".....",i.end(),".....",i.group())
# print("The number of occurrences:",count)


# import re #module for performing regular expression 
# count =0 #count the number of matching found
# matcher=re.finditer("Hi","HiHiHiHi")
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurrences:",count)


# import re
# obj=input("Enter any character ")
# objmatch=re.finditer(obj,"a7b @k9z")
# for match in objmatch:
#     print(match.start(),"....",match.end(),"....",match.group())


# import re 
# a =input("Enter String to perform match operation:")
# mtch=re.match(a,"python is very important language")
# print(mtch)
# if mtch!=None:
#     print("Match found at the beginning level")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("There is no matching at the beginning level")


# import re 
# a =input("Enter String to perform match operation:")
# mtch=re.fullmatch(a,"pythonisvery")
# print(mtch)
# if mtch!=None:
#     print("Match found")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("Full match not found")

#VAlid gmail
# import re 
# s=input('Enter MAil id')
# m=re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com",s)
# if m!=None:
#     print("Valid E-mail Id")
# else :
#     print("Invalid E-Mail id")

#valid mobile number 
import re
mo=input("Enter mobile number")
obj =re.fullmatch("[0-9]\d{9}",mo)
if obj!=None:
    print("Valid Number")
else:
    print("Invalid Number")