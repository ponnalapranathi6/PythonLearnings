#Count the number of digits in a given integer.
num = int(input("enter a number:"))
ans = str(num)  #use str(abs(num)) to ignore minus sign in length for negative numbers
print(len(ans))

#Find the sum of all digits of a given number. Example: 1234 → 10.
sum=0
for i in ans:
    sum=sum+int(i)
print(sum)