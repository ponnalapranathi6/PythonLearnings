#Write a function called greet() that prints: "Hello, Welcome to Python!" Call the function three times.
def greet():
    print("Hello, Welcome to Python!")
greet()
greet()
greet()

#Write a function called square() that accepts a number and prints its square.
def square(num):
    print(num**2)
square(5)

#Write a function that accepts two numbers and returns their sum.
def sum(a,b):
    return a+b
result = sum(4,5)
print(result)

#Write a function that accepts a number and returns whether it is even or odd.
def even_odd(num):
    if num%2==0:
        return "even"
    else:
        return "odd"
ans = even_odd(6)
print(ans)

#Write a function that accepts three numbers and returns the largest number.
def check_largest(num1, num2, num3):
    ans = max(num1, num2, num3)
    return ans
print(check_largest(6,7,1))