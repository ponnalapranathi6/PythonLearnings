#Take marks as input and display the grade: 90–100: A, 75–89: B, 50–74: C, below 50: Fail.
marks = int(input("enter your marks:"))
if marks>=90 and marks<=100:
    print("grade - A")
elif marks>=75 and marks<90:
    print("grade - B")
elif marks>=50 and marks<75:
    print("grade - C")
elif marks>=0 and marks<50:
    print("Fail")
else:
    print("please enter valid marks!!")