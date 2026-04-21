def count_digit(n):
    num =n
    count =0
    if num==0:
        return 1
    
    num = abs(num)

    while num>0:
        count+=1
        num//=10
    return count

print(count_digit(12345))
print(count_digit(0))

def count_digit_str(n):
    count =0

    for ch in n:
        count+=1
    return count

print(count_digit_str("vsbbscew"))

