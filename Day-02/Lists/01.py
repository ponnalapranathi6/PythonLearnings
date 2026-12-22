#Create a list of 5 numbers and print their sum and average.
numbers = [1,4,3,6,9]
print("sum:",sum(numbers))
print("average:",sum(numbers)/len(numbers))

#Find the largest and smallest elements without using max() or min().
numbers_list = [10,4,3,6,9]
numbers_list.sort()
print("first element:",numbers_list[0])
print("last element:",numbers_list[-1])