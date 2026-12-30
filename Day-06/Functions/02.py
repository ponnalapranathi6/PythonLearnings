#Write a function that accepts a name and age and displays: "My name is Pranathi and I am 19 years old" Use positional arguments.
def details(name, age):
    print(f"My name is {name} and I am {age} years old")
details("Pranathi", 19)

#Write a function that accepts a student's name, branch and college name. Call the function using keyword arguments in a different order.
def student(name, branch, college):
    print(name)
    print(branch)
    print(college)
student(branch="IT",name="Pranathi",college="BRECW")
