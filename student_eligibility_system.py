studentName=input("enter student name:")
studentAge=int(input("enter student age:"))
studentMarks=int(input("enter student marks:"))

if studentAge>=18 and studentMarks>=90:
    print("Excellent Performance")
elif studentAge>=18 and studentMarks >=50:
    print("Student",studentName,"is eligible")
else:
    print("Student",studentName,"is NOT eligible")

