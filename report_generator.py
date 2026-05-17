def average_marks(backend_marks, frontend_marks, design_marks):
    return(backend_marks + frontend_marks + design_marks)/3
    


def final_grade(average_marks):
    if average_marks >= 80:
        return "Grade A"
    elif average_marks >= 70:
        return "Grade B"
    elif average_marks >= 60:
        return "Grade C"
    elif average_marks >= 50:
        return "Grade D"
    else:
        return "Grade E"

def student_report(name,backend_marks, frontend_marks, design_marks):
    calculate_average=average_marks(backend_marks, frontend_marks, design_marks)
    grade=final_grade(calculate_average)
    report={
        "name": name,
        "Backend": backend_marks,
        "Frontend": frontend_marks,
        "Design": design_marks,
        "Average": int(calculate_average),
        "Grade": grade,


    }

    return(report)

name=str(input("Enter student name: "))
backend_marks=float(input("Enter Backend marks: "))
frontend_marks=float(input("Enter Frontend marks: "))
design_marks=float(input("Enter Design marks: "))


final_report=student_report(name,backend_marks, frontend_marks, design_marks)
print(final_report)git 