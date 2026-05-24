#when the main program can be divided into similar subproblem the recursion is used 
#recursion uses stack memory
#Recursion is neither space efficient norr time efficient 
#It is easy to code

def factorial(num):
    if num<=1:
        return 1
    return num * factorial(num-1)

print(factorial(7))