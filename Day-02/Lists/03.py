#Remove all duplicate elements from a list.
numbers = [1,2,2,3,5,8,6,4,5,5,8,7,7]
new_numbers = list(set(numbers))
print(new_numbers)

#Create a new list containing only the positive numbers from an existing list.
numbers_list = [1,3,-2,4,-6,-5,4,5]
new_list = []
for num in numbers_list:
    if num>0:
        new_list.append(num)
print(new_list)
