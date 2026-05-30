
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv, os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

students = {}
courses = ["Python", "AI", "DBMS", "Networks", "Data Structures"]

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    return "F"

def register_student():
    sid = id_var.get().strip()
    name = name_var.get().strip()
    dept = dept_var.get().strip()

    try:
        marks = float(marks_var.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid marks")
        return

    students[sid] = {
        "Name": name,
        "Department": dept,
        "Marks": marks,
        "Grade": calculate_grade(marks),
        "Courses": []
    }
    refresh_table()
    messagebox.showinfo("Success", "Student Registered")

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    for sid, s in students.items():
        tree.insert("", "end", values=(sid, s["Name"], s["Department"],
                                       s["Marks"], s["Grade"],
                                       ", ".join(s["Courses"])))

def enroll_course():
    sid = course_sid.get().strip()
    if sid not in students:
        messagebox.showerror("Error", "Student not found")
        return
    course = course_box.get()
    if course not in students[sid]["Courses"]:
        students[sid]["Courses"].append(course)
    refresh_table()
    messagebox.showinfo("Success", "Course Enrolled")

def evaluate_grade():
    sid = eval_sid.get().strip()
    if sid not in students:
        messagebox.showerror("Error", "Student not found")
        return

    s = students[sid]
    result = "Pass" if s["Marks"] >= 50 else "Fail"

    messagebox.showinfo(
        "Grade Evaluation",
        f"Name: {s['Name']}\nMarks: {s['Marks']}\nGrade: {s['Grade']}\nResult: {result}"
    )

def fee_calculation():
    try:
        tuition = float(tuition_var.get())
        hostel = float(hostel_var.get())
        transport = float(transport_var.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid fee values")
        return

    total = tuition + hostel + transport
    fee_label.config(text=f"Final Payable Fee: ₹{total:.2f}")

def directory_scan():
    path = filedialog.askdirectory()
    if not path:
        return
    try:
        files = os.listdir(path)
        messagebox.showinfo("Directory Scan",
                            "\n".join(files[:40]) if files else "No files found")
    except FileNotFoundError:
        messagebox.showerror("Error", "Directory not found")
    except PermissionError:
        messagebox.showerror("Error", "Permission denied")

def save_csv():
    with open("students_v3.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Name","Department","Marks","Grade","Courses"])
        for sid, s in students.items():
            writer.writerow([sid,s["Name"],s["Department"],s["Marks"],
                             s["Grade"],";".join(s["Courses"])])
    messagebox.showinfo("Saved", "Records saved")

def analytics():
    if not students:
        return
    marks = np.array([s["Marks"] for s in students.values()])
    messagebox.showinfo(
        "Analytics",
        f"Highest: {np.max(marks)}\nLowest: {np.min(marks)}\nAverage: {np.mean(marks):.2f}"
    )

def marks_chart():
    if not students:
        return
    names = [s["Name"] for s in students.values()]
    marks = [s["Marks"] for s in students.values()]
    plt.figure(figsize=(6,4))
    plt.bar(names, marks)
    plt.title("Student Marks")
    plt.show()

def grade_chart():
    if not students:
        return
    grades = [s["Grade"] for s in students.values()]
    counts = {}
    for g in grades:
        counts[g] = counts.get(g, 0) + 1
    plt.figure(figsize=(5,5))
    plt.pie(counts.values(), labels=counts.keys(), autopct="%1.1f%%")
    plt.title("Grade Distribution")
    plt.show()

def show_dataframe():
    if not students:
        return
    data = [[sid,s["Name"],s["Department"],s["Marks"],s["Grade"]]
            for sid,s in students.items()]
    df = pd.DataFrame(data, columns=["ID","Name","Department","Marks","Grade"])
    messagebox.showinfo("Pandas DataFrame", str(df))

root = tk.Tk()
root.title("Smart Campus Information System V3")
root.geometry("1000x650")

ttk.Label(root, text="SMART CAMPUS INFORMATION SYSTEM",
          font=("Arial",18,"bold")).pack(pady=10)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

# Registration
tab1 = ttk.Frame(notebook); notebook.add(tab1, text="Registration")
id_var=tk.StringVar(); name_var=tk.StringVar(); dept_var=tk.StringVar(); marks_var=tk.StringVar()
ttk.Label(tab1,text="ID").grid(row=0,column=0,padx=10,pady=10)
ttk.Entry(tab1,textvariable=id_var).grid(row=0,column=1)
ttk.Label(tab1,text="Name").grid(row=1,column=0)
ttk.Entry(tab1,textvariable=name_var).grid(row=1,column=1)
ttk.Label(tab1,text="Department").grid(row=2,column=0)
ttk.Entry(tab1,textvariable=dept_var).grid(row=2,column=1)
ttk.Label(tab1,text="Marks").grid(row=3,column=0)
ttk.Entry(tab1,textvariable=marks_var).grid(row=3,column=1)
ttk.Button(tab1,text="Register",command=register_student).grid(row=4,columnspan=2,pady=10)

# Grade Evaluation
tab2 = ttk.Frame(notebook); notebook.add(tab2, text="Grade Evaluation")
eval_sid=tk.StringVar()
ttk.Label(tab2,text="Student ID").pack(pady=10)
ttk.Entry(tab2,textvariable=eval_sid).pack()
ttk.Button(tab2,text="Evaluate Grade",command=evaluate_grade).pack(pady=10)

# Course Enrollment
tab3 = ttk.Frame(notebook); notebook.add(tab3, text="Course Enrollment")
course_sid=tk.StringVar()
ttk.Label(tab3,text="Student ID").pack(pady=10)
ttk.Entry(tab3,textvariable=course_sid).pack()
course_box=ttk.Combobox(tab3, values=courses)
course_box.pack(pady=10); course_box.current(0)
ttk.Button(tab3,text="Enroll",command=enroll_course).pack()

# Records
tab4 = ttk.Frame(notebook); notebook.add(tab4, text="Records")
tree=ttk.Treeview(tab4,columns=("ID","Name","Department","Marks","Grade","Courses"),show="headings")
for c in ("ID","Name","Department","Marks","Grade","Courses"):
    tree.heading(c,text=c)
tree.pack(fill="both",expand=True)

# Fee
tab5 = ttk.Frame(notebook); notebook.add(tab5, text="Fee Calculator")
tuition_var=tk.StringVar(value="50000")
hostel_var=tk.StringVar(value="5000")
transport_var=tk.StringVar(value="10000")
ttk.Label(tab5,text="Tuition Fee").grid(row=0,column=0,padx=10,pady=10)
ttk.Entry(tab5,textvariable=tuition_var).grid(row=0,column=1)
ttk.Label(tab5,text="Hostel Fee").grid(row=1,column=0)
ttk.Entry(tab5,textvariable=hostel_var).grid(row=1,column=1)
ttk.Label(tab5,text="Transport Fee").grid(row=2,column=0)
ttk.Entry(tab5,textvariable=transport_var).grid(row=2,column=1)
ttk.Button(tab5,text="Calculate Fee",command=fee_calculation).grid(row=3,columnspan=2,pady=10)
fee_label=ttk.Label(tab5,text="Final Payable Fee: ₹0")
fee_label.grid(row=4,columnspan=2)

# Analytics
tab6 = ttk.Frame(notebook); notebook.add(tab6, text="Analytics")
ttk.Button(tab6,text="Performance Analytics",command=analytics).pack(pady=10)
ttk.Button(tab6,text="Marks Chart",command=marks_chart).pack(pady=10)
ttk.Button(tab6,text="Grade Chart",command=grade_chart).pack(pady=10)
ttk.Button(tab6,text="Pandas DataFrame",command=show_dataframe).pack(pady=10)

# File & Directory
tab7 = ttk.Frame(notebook); notebook.add(tab7, text="Files & Scanner")
ttk.Button(tab7,text="Save CSV",command=save_csv).pack(pady=10)
ttk.Button(tab7,text="Directory Scanner",command=directory_scan).pack(pady=10)

root.mainloop()
