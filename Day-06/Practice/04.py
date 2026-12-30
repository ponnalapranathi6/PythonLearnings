#Find the GCD (HCF) of two numbers using a loop.
num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))
gcd = 1
if num1==0:
    gcd=num2
elif num2==0:
    gcd=num1
else:
    smaller = min(num1, num2)
    for i in range(1,smaller+1):
        if(num1%i==0 and num2%i==0):
            gcd = i
print(f"gcd of {num1} and {num2} is {gcd}")