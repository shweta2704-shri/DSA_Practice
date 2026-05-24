#function

# def hello():
#     print("hello world")
# hello()
# hello()    

#---------------------------------------------------------------------------------#

# def arithematic():
#     a = int(input("Enter value of a:"))
#     b = int(input("Enter value of b:"))
#     sum = a+b
#     sub = a-b
#     div = a/b
#     mul = a*b
#     return sum, sub, div, mul

# # print(arithematic())
# result = arithematic()
# print("Arithematic = " ,result)

#---------------------------------------------------------------------------------#

#how many types of arguments we pass in function?
# 1. Positional argument
# 2. Keyword argument
# 3. default argument
# 4. variable length argument/variable number of argument

#---------------------------------------------------------------------------------#

# 1. Positional argument

# def arithematic(a,b):
#     sum = a+b
#     sub = a-b
#     div = a/b
#     mul = a*b
#     return sum, sub, div, mul


# result = arithematic(5,5)
# print("Arithematic = " ,result)

#---------------------------------------------------------------------------------#

# 2. Keyword argument
# def credential(username ,password):
#     if username == password:
#         print("login Successfully")
#     else:
#         print("invalid credentials")
# credential(username ="admin" , password="admin")    

#---------------------------------------------------------------------------------#

# 3. default argument    
# def cityName(city = "Pune"):
#     print(city)
# cityName("Nagpur")
# cityName("Mumbai")
# cityName()

#---------------------------------------------------------------------------------#

# 4. variable length argument/variable number of argument

# def cityName(*name):
#     print(name)
# cityName("Nagpur" , "Delhi" , "Mumbai" , "Pune")    

#---------------------------------------------------------------------------------#

#modularity approach in function
    ##modularity approach in function
import sys
def add():
    a = int(input("Enter values of A:"))
    b = int(input("Enter values of B:"))
    print(a+b)

def sub():
    a = int(input("Enter values of A:"))
    b = int(input("Enter values of B:"))
    print(a-b)

def div():
    a = int(input("Enter values of A:"))
    b = int(input("Enter values of B:"))
    print(a/b)
    
def mul():
    a = int(input("Enter values of A:"))
    b = int(input("Enter values of B:"))
    print(a*b)

while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Division")
    print("4. Multiplication")
    print("5. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        add() #calling function 
    elif choice == 2:
        sub() #calling function
    elif choice == 3:
        div() #calling funtion
    elif choice == 4:
        mul() #calling function
    elif choice == 5:
        sys.exit()