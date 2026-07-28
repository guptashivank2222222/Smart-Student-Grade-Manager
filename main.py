from operations import save_marks
from tkinter import ttk
from operations import get_complete_record
from tkinter import *
import tkinter.messagebox as messagebox

from database import (
    create_student_table,
    create_marks_table,
    create_result_table,
    save_student,
    check_roll_no_exists,
    get_all_students,
    update_student,
    delete_student
)



# Create Database Tables

create_student_table()
create_marks_table()
create_result_table()


# ==========================
# Main Window
# ==========================
window = Tk()
window.title("Smart Student Grade Manager")
window.state("zoomed")
window.resizable(False, False)


# ==========================
# Main Content Frame
# ==========================
content_frame = Frame(window)
content_frame.pack(fill="x", padx=20, pady=10)


# ==========================
# Student Registration Frame
# ==========================
student_frame = LabelFrame(
    content_frame,
    text="Student Registration",
    padx=20,
    pady=20
)

student_frame.pack(
    side=LEFT,
    fill="both",
    expand=True,
    padx=(0, 10)
)


# Roll Number
roll_label = Label(
    student_frame,
    text="Roll Number",
    width=20,
    anchor="w"
)
roll_label.grid(row=0, column=0, pady=10)

roll_entry = Entry(student_frame, width=40)
roll_entry.grid(row=0, column=1)


# Student Name
name_label = Label(
    student_frame,
    text="Student Name",
    width=20,
    anchor="w"
)
name_label.grid(row=1, column=0, pady=10)

name_entry = Entry(student_frame, width=40)
name_entry.grid(row=1, column=1)


# Department
department_label = Label(
    student_frame,
    text="Department",
    width=20,
    anchor="w"
)
department_label.grid(row=2, column=0, pady=10)

department_entry = Entry(student_frame, width=40)
department_entry.grid(row=2, column=1)


def save_student_click():
    roll_no = roll_entry.get()
    name = name_entry.get()
    department = department_entry.get()

    if check_roll_no_exists(roll_no):
        print("Roll Number already exists!")
        return

    save_student(roll_no, name, department)

    roll_entry.delete(0, END)
    name_entry.delete(0, END)
    department_entry.delete(0, END)

    print("Student Saved Successfully!")


save_button = Button(
    student_frame,
    text="Save Student",
    command=save_student_click
)

save_button.grid(
    row=3,
    column=0,
    columnspan=2,
    pady=20
)


# ==========================
# Marks Entry Frame
# ==========================
marks_frame = LabelFrame(
    content_frame,
    text="Marks Entry",
    padx=20,
    pady=20
)

marks_frame.pack(
    side=RIGHT,
    fill="both",
    expand=True,
    padx=(10, 0)
)


# Roll Number
marks_roll_label = Label(
    marks_frame,
    text="Roll Number",
    width=20,
    anchor="w"
)

marks_roll_label.grid(row=0, column=0, pady=5)

marks_roll_entry = Entry(
    marks_frame,
    width=40
)

marks_roll_entry.grid(row=0, column=1)


# Python
python_label = Label(
    marks_frame,
    text="Python",
    width=20,
    anchor="w"
)

python_label.grid(row=1, column=0, pady=5)

python_entry = Entry(
    marks_frame,
    width=40
)

python_entry.grid(row=1, column=1)


# DBMS
dbms_label = Label(
    marks_frame,
    text="DBMS",
    width=20,
    anchor="w"
)

dbms_label.grid(row=2, column=0, pady=5)

dbms_entry = Entry(
    marks_frame,
    width=40
)

dbms_entry.grid(row=2, column=1)


# Networking
networking_label = Label(
    marks_frame,
    text="Networking",
    width=20,
    anchor="w"
)

networking_label.grid(row=3, column=0, pady=5)

networking_entry = Entry(
    marks_frame,
    width=40
)

networking_entry.grid(row=3, column=1)


# Operating System
os_label = Label(
    marks_frame,
    text="Operating System",
    width=20,
    anchor="w"
)

os_label.grid(row=4, column=0, pady=5)

os_entry = Entry(
    marks_frame,
    width=40
)

os_entry.grid(row=4, column=1)


# Web Development
web_label = Label(
    marks_frame,
    text="Web Development",
    width=20,
    anchor="w"
)

web_label.grid(row=5, column=0, pady=5)

web_entry = Entry(
    marks_frame,
    width=40
)

web_entry.grid(row=5, column=1)



# Save Marks Function

def save_marks_click():

    save_marks(
        marks_roll_entry.get(),
        python_entry.get(),
        dbms_entry.get(),
        networking_entry.get(),
        os_entry.get(),
        web_entry.get()
    )

    marks_roll_entry.delete(0, END)
    python_entry.delete(0, END)
    dbms_entry.delete(0, END)
    networking_entry.delete(0, END)
    os_entry.delete(0, END)
    web_entry.delete(0, END)

    load_students()

    print("Marks Saved Successfully!")

# Evaluate Result Button

save_marks_button = Button(
    marks_frame,
    text="Evaluate Result",
    command=save_marks_click
)

save_marks_button.grid(
    row=6,
    column=0,
    columnspan=2,
    pady=20
)

bottom_frame = Frame(window)

bottom_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)



# Search Student Record Frame

search_frame = LabelFrame(
    bottom_frame,
    text="Search Student Record",
    padx=20,
    pady=20
)

search_frame.pack(
    fill="both",
    expand=True
)


# Roll Number Label

search_roll_label = Label(
    search_frame,
    text="Roll Number",
    width=20,
    anchor="w"
)

search_roll_label.grid(
    row=0,
    column=0,
    pady=10
)



# Roll Number Entry


search_roll_entry = Entry(
    search_frame,
    width=40
)

search_roll_entry.grid(
    row=0,
    column=1,
    pady=10
)

# Search Record Function

def search_record_click():

    data = get_complete_record(
        search_roll_entry.get()
    )

    if data is None:
        data = "No Data Found"

    result_window = Toplevel()

    result_window.title(
        "Student Report"
    )

    result_window.geometry(
        "700x500"
    )

    result_window.resizable(
        False,
        False
    )

    heading_label = Label(
        result_window,
        text="STUDENT COMPLETE REPORT",
        font=("Arial", 16, "bold")
    )

    heading_label.pack(
        pady=15
    )

    report_text = Text(
        result_window,
        font=("Consolas", 12)
    )

    report_text.pack(
        fill=BOTH,
        expand=True,
        padx=20,
        pady=10
    )

    report_text.insert(
        END,
        str(data)
    )

    report_text.config(
        state="disabled"
    )


# Search Record Button

search_button = Button(
    search_frame,
    text="Search Record",
    width=20,
    command=search_record_click
)

search_button.grid(
    row=1,
    column=0,
    columnspan=2,
    pady=20
)
# ==========================
# Update Button
# ==========================

def update_student_click():
    ...
update_button = Button(
    student_frame,
    text="Update Student",
    width=18,
    command=update_student_click
)

update_button.grid(
    row=4,
    column=0,
    columnspan=2,
    pady=10
)



# Delete Button
def delete_student_click():
    ...
delete_button = Button(
    student_frame,
    text="Delete Student",
    width=18,
    command=delete_student_click
)

delete_button.grid(
    row=5,
    column=0,
    columnspan=2,
    pady=10
)

# Student List Frame
student_list_frame = LabelFrame(
    bottom_frame,
    text="Student List",
    padx=20,
    pady=20
)

student_list_frame.pack(
    fill="both",
    expand=True,
    pady=10
)

# Student Treeview


student_tree = ttk.Treeview(
    student_list_frame,
    columns=(
        "roll_no",
        "name",
        "department"
    ),
    show="headings",
    height=10
)

student_tree.heading(
    "roll_no",
    text="Roll Number"
)

student_tree.heading(
    "name",
    text="Student Name"
)

student_tree.heading(
    "department",
    text="Department"
)

student_tree.column(
    "roll_no",
    width=150,
    anchor=CENTER
)

student_tree.column(
    "name",
    width=250,
    anchor=CENTER
)

student_tree.column(
    "department",
    width=200,
    anchor=CENTER
)


# Scrollbar


scrollbar = Scrollbar(
    student_list_frame,
    orient=VERTICAL,
    command=student_tree.yview
)

student_tree.configure(
    yscrollcommand=scrollbar.set
)

scrollbar.pack(
    side=RIGHT,
    fill=Y
)

student_tree.pack(
    fill=BOTH,
    expand=True
)



# Load Students
def load_students():
    ...
    student_tree.delete(
        *student_tree.get_children()
    )

    students = get_all_students()

    for student in students:

        student_tree.insert(
            "",
            END,
            values=student
        )



    # Auto Fill Student Details
    def on_student_select(event):
        selected_item = student_tree.focus()

        if selected_item == "":
            return

        data = student_tree.item(
            selected_item,
            "values"
        )

        roll_entry.delete(0, END)
        name_entry.delete(0, END)
        department_entry.delete(0, END)

        roll_entry.insert(0, data[0])
        name_entry.insert(0, data[1])
        department_entry.insert(0, data[2])
        student_tree.bind("<Double-1>", on_student_select)



def update_student_click():

                roll_no = roll_entry.get()
                name = name_entry.get()
                department = department_entry.get()

                if roll_no == "":
                    print("Select Student First")
                    return

                update_student(
                    roll_no,
                    name,
                    department
                )

                load_students()

                print("Student Updated Successfully")

                # Delete Student


def delete_student_click():

                    roll_no = roll_entry.get()

                    if roll_no == "":
                        print("Select Student First")
                        return

                    answer = messagebox.askyesno(
                        "Confirm",
                        "Do you want to delete this student?"
                    )

                    if not answer:
                        return

                    delete_student(roll_no)

                    roll_entry.delete(0, END)
                    name_entry.delete(0, END)
                    department_entry.delete(0, END)

                    load_students()

                    messagebox.showinfo(
                        "Success",
                        "Student Deleted Successfully"
                    )


            # Refresh Button



refresh_button = Button(
    student_list_frame,
    text="Refresh",
    width=15,
    command=load_students
)

refresh_button.pack(
    pady=10
)

load_students()

window.mainloop()


