s = "hello"

rev =""

for ch in s:
    rev = ch+rev

print(rev)



def reverse_num(n):
    n1 = n
    rev =0
    while n1>0:
        last = n1%10
        rev = rev*10+last
        n1//=10
    return rev

print(reverse_num(1234567))



s = "hello"
rev = ''.join(reversed(s))
print(rev)   # olleh


s = "hello"
rev = s[::-1]
print(rev)   # olleh