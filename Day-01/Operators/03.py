#Write a Python program that takes two numbers as input and checks whether both numbers are positive using the and operator.
first = int(input("Enter first number: "))
second = int(input("Enter second number: "))
print(first>0 and second>0)

#Write a Python program that takes a person's age as input and checks whether they are eligible for a student discount (age below 18) or a senior citizen discount (age 60 or above) using the or operator.
age = int(input("Enter your age: "))
print(age<18 or age>=60)