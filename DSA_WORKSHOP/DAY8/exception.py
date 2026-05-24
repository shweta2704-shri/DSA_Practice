try:
    a = int (input("Enter first number:"))
    b = int (input("Enter second number:"))
    print(a/b)
except ZeroDivisionError:
    print("Cannot be devided by zero")
except ValueError:
    print("Enter only integer value:")
finally:
    print("I always executed")
# except(ZeroDivisionError,ValueError)as msg:
#     print(msg)