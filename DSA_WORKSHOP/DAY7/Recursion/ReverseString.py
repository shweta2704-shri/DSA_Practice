def ReverseAString(str):
    if len(str)<=1:
        return str
    return str[len(str)-1]+ReverseAString(str[0:len(str)-1])

print(ReverseAString('Python'))
print(ReverseAString('P'))

