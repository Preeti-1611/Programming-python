def sum_digit(s):
    sum =0
    
    for ch in s:
        ch = int(ch)
        sum+=ch
    return sum

print(sum_digit("123"))
