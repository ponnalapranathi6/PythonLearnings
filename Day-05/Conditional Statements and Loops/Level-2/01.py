#Take a number as input and print its multiplication table up to 10.
num = int(input("enter a number:"))
for i in range(1, 11):
    print(num,"*",i,"=",num*i)

#Find the factorial of a given number using a loop.
fact=1
for i in range(num,0,-1):
    fact=fact*i
print("factorial of",num,"is:",fact)