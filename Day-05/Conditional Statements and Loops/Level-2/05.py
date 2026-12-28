#Print all numbers divisible by both 3 and 5 between 1 and 100.
for i in range(1,101):
    if(i%3==0 and i%5==0):
        print(i)

#Find the largest among three numbers using conditional statements.
a,b,c = 1,2,3
if(a>b):
    if(a>c):
        print(a,"is larger number")
    else:
        print(c,"is larger number")
else:
    if(b>c):
        print(b,"is larger number")
    else:
        print(c,"is larger number")