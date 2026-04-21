def armstrong(n):
    num = n
    total = 0
    nod = len(str(num))

    while num>0:
        last = num%10
        total = total+last**nod
        num//=10
    return total == n

print(armstrong(153))




nums = [1,2,3,4,5]

for num in nums:
    if num==3:
        break
else :
    print("loop completed without finding 3")