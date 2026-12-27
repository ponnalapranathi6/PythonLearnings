#Create a dictionary containing your name, age, branch, and CGPA. Print each value separately.
student = {"name":"pranathi", "age":19, "branch":"IT", "cgpa":8.34}
print(student.get("name"))
print(student.get("age"))
print(student.get("branch"))
print(student.get("cgpa"))

#change the student's age to 21, cgpa to 8.5, remove branch and print the final result
student.update({"age":21, "cgpa":8.5})
student.pop("branch")
print(student.items())