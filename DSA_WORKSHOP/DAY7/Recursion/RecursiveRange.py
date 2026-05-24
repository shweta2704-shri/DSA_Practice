def RecursiveRange(num):
    if num<=0:
        return 0
    return num + RecursiveRange(num-1)

print(RecursiveRange(18))