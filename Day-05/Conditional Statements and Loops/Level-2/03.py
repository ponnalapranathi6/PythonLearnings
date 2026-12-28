#Reverse a given number. Example: 1234 → 4321.
num = int(input("enter a number:"))
if num<0:
    sign = -1
else:
    sign = 1
str_num = str(abs(num))
ans = str_num[::-1]
print("reversed number is:",int(ans)*sign)