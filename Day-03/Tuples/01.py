#Create a tuple containing 5 elements and print its length.
numbers = (1,4,2,6,9)
print(len(numbers))

#Find the maximum and minimum elements in a tuple.
new_list = list(numbers)
new_list.sort()
numbers = tuple(new_list)
print("max element:",numbers[-1])
print("min element:",numbers[0])
