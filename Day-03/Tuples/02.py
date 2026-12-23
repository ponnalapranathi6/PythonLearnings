#Count how many times a given element appears in a tuple.
numbers = (1,2,2,6,4,4,8,3,4,5,5,3,5)
print(numbers.count(1))

#Convert a tuple into a list, add an element, and convert it back.
my_tuple = (4,3,5,6,3,8)
my_list = list(my_tuple)
my_list.append(10)
my_tuple = tuple(my_list)
print(my_tuple)