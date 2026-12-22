#Count the number of even and odd elements in a list.
numbers = [1,4,3,6,8]
evenCount=0
oddCount=0
for num in numbers:
    if num%2==0:
        evenCount+=1
    else:
        oddCount+=1
print("no. of even numbers:",evenCount)
print("no. of odd numbers:",oddCount)