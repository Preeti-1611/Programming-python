even =[]
odd =[]

for i in range(0,11):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)


print("the even numbers are ",even)
print("the odd numbers are ",odd)



#count even odd

count_even =0
count_odd =0

for i in range(0,11):
    if i%2==0:
        count_even+=1
    else:
        count_odd+=1

print("the count of even numbers are ",count_even)
print("the count of odd numbers are ",count_odd)