def factorial(n):
    fact =1
    for i in range(1,n+1):
       fact*=i
    return fact

print(factorial(5))



def facot(n):
    if n==0 or n==1:
        return 1
    return n*facot(n-1)

print(facot(5))