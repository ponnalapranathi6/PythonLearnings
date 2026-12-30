#Check whether a given number is a palindrome. Example: 121 → Palindrome.
num = 1001
rev = 0
temp = num
while temp!=0:
    rem = temp%10
    rev = rev*10+rem
    temp = temp//10
if(num == rev):
    print(f"{num} is palindrome!!")
else:
    print(f"{num} is not a palindrome!!")