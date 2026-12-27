#Find common elements
"""
Find:
1. Common programming languages.
2. Languages present only in A.
3. All unique languages.
"""

A = {"Python", "Java", "C", "C++"}
B = {"Python", "JavaScript", "C++", "HTML"}
#1
print("common elements:",A&B)
#2
print("Languages present only in A",A-B)
#3
print("All unique languages:",A|B)