a = [3,6,2,2,8,6]

left =0
right = len(a)-1

while  left<right:
    a[left],a[right] = a[right],a[left]
    left+=1
    right-=1
    
print("the reverse of the array is ",a)