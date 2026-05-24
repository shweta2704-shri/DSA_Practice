#why python is called as a dynamically types language
age= 21
pi= 3.14
name="Shweta"
result= True
print(type(age))
print(type(pi))
print(type(name))
print(type(result))

#to check address of variable use id
print(id(age))
print(id(pi))
print(id(name))
print(id(result))

#why all fundamental datatypes are immutable(non changable)
math =50
chem =50
phy =50
print(id(math))
print(id(chem))
print(id(phy))

#simple if 
print(2+2)
print("2"+"2")
#typecasting 
a= int(input("Enter first number:"))
b= int (input("Enter the second number:"))
print(a+b)

#int() used to convert in integer 3.14=int=3
print(int(3.14))
#print(int(10+5j))
print(int(True)) #=1
print(int(False)) #0
#print (int("4.22"))
print(int("4"))
#print(int("Shweta"))
#We cant convert complex into int

#float() used to convert
print(float(3))
#print(float(50+2j))
print(float(True))
print(float(False))
print(float(4.22))
print(float("4"))
#print(float("name"))

#complex() used to convert
print(complex(3))
print(complex(12,5))
print(complex(True))
print(complex(False))
print(complex ("5"))
print(complex("5.6"))
print(complex(5,-3))
print(complex(True,False))

#bool() is used to convert
print(bool(0))
print(bool(15))
print(bool(3.14))
print(bool(0.0))
print(bool(1+2j))
print(bool(0+0j))
print(bool(-1))
print(bool(False))
print(bool(True))
print(bool(""))

#simple if
a=int(input("Enter any single digit:"))
if a>0:
    print("POSITIVE NUMBER")
if a<0:
    print("NEGATIVE NUMBER")
if a==0:
    print("ZERO")

#assignment
day=input("Enter day:")
if day== "Saturday" or day=="Sunday" :
     print("Weekend")  
else:
    print("working day")   

per = 65 
if per >=65:
    print("grade A")
elif per <=65 and per >=50:
    print("Grade B")
else:
    print("Fail")

    #assignment

chr = ord(input("Enter any one character:")) 
if chr >=65 and chr<=90:
    print("upper case") 
elif chr >=97 and chr<=122:
    print("lower case") 
elif chr >=48 and chr <=57:
    print("digit")
else:
    print("special symbol")    

 #membership
name = "help4code"   
print('z' in name)
print('z' not in name)

#identity operator (used to compare address)
math = 50
chem = 50
print(math is chem)

#for(initialization; condition; inc/dec)
for i in range(5,10):
    print(i)

#
for i in range(2,11,2):
    print(i)    
#decrement
for i in range(5,0,-1):
    print(i)  
#table
for i in range(1,11):
    print(i*2)          