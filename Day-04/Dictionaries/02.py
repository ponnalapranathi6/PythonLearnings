#Print all keys and values separately using loops.
student = {"name": "Pranathi", "maths": 90, "python": 95, "java": 85}

#looping through keys 
for keys in student:
    print(keys)

#looping through values 
for values in student.values():
    print(values)

#looping through keys and values
for keys, values in student.items():
    print(keys,":",values)

#Check keys existence
print("age" in student)
print("name" in student)