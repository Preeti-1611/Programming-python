def fibo(n):
    a =0
    b =1
    for i in range(2,n+1):
        c=a+b
        b=c
        a=b
    return b

print(fibo(5))



def fib(n):
    if n==0:
        return 0
    
    if n==1:
        return 1
    
    return fib(n-1)+fib(n-2)

print(fib(4))