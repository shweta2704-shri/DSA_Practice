def Palindrome(num):
    if len(num)==0:
        return True
    if num[0]!= num[len(num)-1]:
        return False
    return Palindrome(num[1:-1])

print(Palindrome('awesome'))
    