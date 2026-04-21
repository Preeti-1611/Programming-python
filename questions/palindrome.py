def palindrome_is(n):
    num = n
    rev =0

    while num>0:
        last = num%10
        rev =rev*10+last
        num//=10
    return rev ==n

print(palindrome_is(12321))
print(palindrome_is(12345))


def palindrome_str(n):
    left =0
    right =len(n)-1

    while left<right:
        if n[left]!=n[right]:
            return False
        left+=1
        right-=1
    return True 

print(palindrome_str("madam"))
print(palindrome_str("hello"))