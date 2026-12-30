#Print the Fibonacci series up to n terms.
n = int(input("enter the value of n:"))
a,b=0,1
fib=0
for i in range(n):
    fib=a+b
    print(a)
    a=b
    b=fib