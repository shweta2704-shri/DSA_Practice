#we have to print table of 2 to 20 
for i in range (1,11): 
 
  print(i*2," ",i*3," ",i*4," ",i*5," ",i*6," ",i*7," ",i*8," ",i*9," ",i*10)
print("-------------------------------------------------------------------------")
for i in range (1,11): 
 
  print(i*11," ",i*12," ",i*13," ",i*14," ",i*15," ",i*16," ",i*17," ",i*18," ",i*19," ",i*20)

#write a program to accept there paper marks and calculate total, percentage and check if he/she is passed in all the subject so print pass else print fail
#if percentage is greater then 65 and gender ="male" so he is eligible for placement else not eligible

print("Enter the Marks of the following subject out of 100")
a=int(input("AI:"))
b=int(input("DBMS:"))
c=int(input("JAVA:"))
gender=input("Enter your Gender (M-MALE/F-FEMALE)")
d=a+b+c
print("TOTAL:", d)
f=int( (d/300)*100)
print("PERCENTAGE:",f)
if a >35 and b >35 and c >35 :
  print("PASS")
else:
  print("FAIL")

#check eligibility
if f>=65 and  gender == "M" :
  print("ELIGIBLE FOR PLACEMENT")
else:
   print("NOT ELIGIBLE FOR PLACEMENT")  

# 1    5
# 2    4
# 4    2
# 5    1

for i, j in zip(range(1,6), range(5,0,-1)):
  if i and j ==3 :
    continue 
  print(i," ",j)
  
