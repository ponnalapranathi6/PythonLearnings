#Check whether a given number is an Armstrong number. Example: 153 → 1³ + 5³ + 3³ = 153.
num = 1634
temp = num
ans=0
num_str = str(temp)
digits = len(num_str)
while temp!=0:
    rem = temp%10
    ans = ans + rem**digits
    temp = temp//10
if num == ans:
    print(f"{num} is an armstrong number!")
else:
    print(f"{num} is not an armstrong number!")