import csv
f =open("Employee.csv",'a')
a= csv.writer(f)
#a.writerow(["EmpID","EmpName","Emp_Age"])
empid=int(input("Enter your EMPID:"))
empname=input("Enter your EMP_Name:")
age=int(input("Enter your EMP_Age:"))
a.writerow([empid,empname,age])

print("File has Created")