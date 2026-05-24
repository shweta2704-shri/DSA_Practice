import logging
logging.basicConfig(filename="newfile.txt",level=logging.DEBUG)
try:
   a = int (input("Enter first number:"))
   b = int (input("Enter second number:"))
   print(a/b)
except (ZeroDivisionError ,ValueError) as message:

    print(message)
    logging.exception(message)
print("Logging Level is set up. Check 'newfile.txt' for log details.")