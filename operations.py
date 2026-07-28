from tkinter import *
from tkinter import messagebox


from database import (
    check_roll_no_exists,
    check_marks_exists,
    insert_marks,
    save_result,
    search_student,
    get_marks,
    search_marks,
    search_result
)



def save_student(roll_no, name, department):
    roll_no = roll_no.strip()
    name = name.strip()
    department = department.strip()

    if roll_no == "":
        messagebox.showerror("Error", "Roll Number Required")
        return

    if not roll_no.isalnum():
        messagebox.showerror(
            "Error",
            "Roll Number Must Contain Only Letters And Numbers"
        )
        return

    if len(roll_no) > 20:
        messagebox.showerror("Error", "Roll Number Too Long")
        return

    if name == "":
        messagebox.showerror("Error", "Name Required")
        return

    if len(name) > 100:
        messagebox.showerror("Error", "Name Too Long")
        return

    if department == "":
        messagebox.showerror("Error", "Department Required")
        return

    if len(department) > 100:
        messagebox.showerror("Error", "Department Too Long")
        return





# Calculate Percentage

def calculate_percentage(total_marks):
    return (total_marks / 500) * 100



# Calculate Grade

def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 50:
        return "D"

    else:
        return "F"



# Result Summary Window

def show_result_summary(
    roll_no,
    total_marks,
    percentage,
    grade
):

    result_window = Toplevel()

    result_window.title("Student Result")
    result_window.geometry("500x350")
    result_window.resizable(False, False)

    Label(
        result_window,
        text="RESULT SUMMARY",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    Label(
        result_window,
        text=f"Roll Number : {roll_no}",
        font=("Arial", 12)
    ).pack(pady=10)

    Label(
        result_window,
        text=f"Total Marks : {total_marks}",
        font=("Arial", 12)
    ).pack(pady=10)

    Label(
        result_window,
        text=f"Percentage : {percentage:.2f}%",
        font=("Arial", 12)
    ).pack(pady=10)

    Label(
        result_window,
        text=f"Grade : {grade}",
        font=("Arial", 12, "bold")
    ).pack(pady=10)



# Save Marks

def save_marks(
    roll_no,
    python_marks,
    dbms_marks,
    networking_marks,
    os_marks,
    web_marks
):

    roll_no = roll_no.strip()

    if roll_no == "":
        messagebox.showerror(
            "Error",
            "Roll Number Required"
        )
        return

    if not check_roll_no_exists(roll_no):
        messagebox.showerror(
            "Error",
            "Student Not Found"
        )
        return

    if check_marks_exists(roll_no):
        messagebox.showerror(
            "Error",
            "Marks Already Saved"
        )
        return

    marks = [
        python_marks,
        dbms_marks,
        networking_marks,
        os_marks,
        web_marks
    ]

    for mark in marks:

        if mark == "":
            messagebox.showerror(
                "Error",
                "All Marks Required"
            )
            return

        if not mark.isdigit():
            messagebox.showerror(
                "Error",
                "Marks Must Be Numeric"
            )
            return

        mark = int(mark)

        if mark < 0 or mark > 100:
            messagebox.showerror(
                "Error",
                "Marks Must Be Between 0 And 100"
            )
            return

    insert_marks(
        roll_no,
        int(python_marks),
        int(dbms_marks),
        int(networking_marks),
        int(os_marks),
        int(web_marks)
    )

    total_marks = (
        int(python_marks)
        + int(dbms_marks)
        + int(networking_marks)
        + int(os_marks)
        + int(web_marks)
    )

    percentage = calculate_percentage(total_marks)

    grade = calculate_grade(percentage)

    save_result(
        roll_no,
        total_marks,
        percentage,
        grade
    )

    show_result_summary(
        roll_no,
        total_marks,
        percentage,
        grade
    )

    messagebox.showinfo(
        "Success",
        "Marks Saved Successfully"
    )




    # Generate Result


def generate_result(roll_no):

        roll_no = roll_no.strip()

        if roll_no == "":
            messagebox.showerror(
                "Error",
                "Roll Number Required"
            )
            return

        marks_data = get_marks(roll_no)

        if not marks_data:
            messagebox.showerror(
                "Error",
                "Marks Not Found"
            )
            return

        total_marks = (
                marks_data[1]
                + marks_data[2]
                + marks_data[3]
                + marks_data[4]
                + marks_data[5]
        )

        percentage = calculate_percentage(
            total_marks
        )

        grade = calculate_grade(
            percentage
        )

        save_result(
            roll_no,
            total_marks,
            percentage,
            grade
        )

        messagebox.showinfo(
            "Result Generated",
            f"Total = {total_marks}\n"
            f"Percentage = {percentage:.2f}%\n"
            f"Grade = {grade}"
        )


def get_complete_record(roll_no):
        roll_no = roll_no.strip()

        if roll_no == "":
            return "Roll Number Required"

        student_data = search_student(roll_no)

        if not student_data:
            return "Student Not Found"

        marks_data = search_marks(roll_no)
        result_data = search_result(roll_no)

        output = ""

        output += "========== STUDENT DETAILS ==========\n\n"

        output += f"ROLL NUMBER : {student_data[0]}\n"
        output += f"NAME : {student_data[1]}\n"
        output += f"DEPARTMENT : {student_data[2]}\n\n"

        output += "========== SUBJECT MARKS ==========\n\n"

        if marks_data:

            output += f"PYTHON : {marks_data[1]}\n"
            output += f"DBMS : {marks_data[2]}\n"
            output += f"NETWORKING : {marks_data[3]}\n"
            output += f"OPERATING SYSTEM : {marks_data[4]}\n"
            output += f"WEB DEVELOPMENT : {marks_data[5]}\n\n"

        else:

            output += "Marks Not Found\n\n"

        output += "========== RESULT ==========\n\n"

        if result_data:

            output += f"TOTAL MARKS : {result_data[1]}\n"
            output += f"PERCENTAGE : {result_data[2]:.2f}%\n"
            output += f"GRADE : {result_data[3]}"

        else:

            output += "Result Not Found"

        return output