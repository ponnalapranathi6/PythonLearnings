#Perform set operations
A = {2,3,4}
B = {4,7,5}
#union
print(A|B)
print(A.union(B))
#intersection
print(A&B)
print(A.intersection(B))
#difference
print(A-B)
print(B-A)
#symmetric difference
print(A^B)
print(A.symmetric_difference(B))

#Remove duplicates
numbers = [10, 20, 10, 30, 20, 40, 30, 50]
new_list = list(set(numbers))
print(new_list)