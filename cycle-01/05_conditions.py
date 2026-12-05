stu_marks = int(input("Enter student marks: "))

grade = ""
result = ""

if (stu_marks >= 90):
    grade = "Grade O"
    result = "Pass"
elif (stu_marks >= 70):
    grade = "Grade A"
    result = "Pass"
elif (stu_marks >= 50):
    grade = "Grade B"
    result = "Pass"
elif (stu_marks >= 30):
    grade = "Grade C"
    result = "Pass"
else:
    grade = "Grade F"
    result = "Fail"

print("Student has " + result + " the exam with " + grade)
