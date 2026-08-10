def marks_grade(marks):
    if marks>=90:
        return "A+"
    elif marks>=80:
        return "A"
    elif marks>=70:
        return "B"
    elif marks>=60:
        return "C"
    elif marks>=50:
        return "D"
    elif marks>=40:
        return "E"
    else:
        return "Failed"


marks  = int(input("Enter the marks:"))

print(marks_grade(marks))
