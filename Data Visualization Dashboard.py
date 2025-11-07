import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

def get_marks():
    try:
        marks = list(map(float, marks_entry.get().split(',')))
        if len(marks) != 5:
            messagebox.showerror("Input Error", "Please enter exactly 5 marks separated by commas.")
            return None
        return marks
    except ValueError:
        messagebox.showerror("Input Error", "Please enter only numeric values separated by commas.")
        return None

def show_bar_graph():
    marks = get_marks()
    if marks is None:
        return
    subjects = ['Math', 'Science', 'English', 'History', 'Computer']
    plt.bar(subjects, marks, color='skyblue')
    plt.title('Student Marks - Bar Graph')
    plt.xlabel('Subjects')
    plt.ylabel('Marks')
    plt.show()

def show_pie_chart():
    marks = get_marks()
    if marks is None:
        return
    subjects = ['Math', 'Science', 'English', 'History', 'Computer']
    plt.pie(marks, labels=subjects, autopct='%1.1f%%', startangle=90)
    plt.title('Marks Distribution - Pie Chart')
    plt.show()

def show_line_chart():
    marks = get_marks()
    if marks is None:
        return
    subjects = ['Math', 'Science', 'English', 'History', 'Computer']
    plt.plot(subjects, marks, marker='o', color='purple', linewidth=2)
    plt.title('Student Marks - Line Chart')
    plt.xlabel('Subjects')
    plt.ylabel('Marks')
    plt.grid(True)
    plt.show()

# GUI setup
root = tk.Tk()
root.title("Interactive Data Visualization Dashboard")
root.geometry("500x400")
root.configure(bg="#f0f8ff")

title_label = tk.Label(root, text="Interactive Data Visualization Dashboard", font=('Arial', 16, 'bold'), bg="#f0f8ff")
title_label.pack(pady=15)

instruction_label = tk.Label(root, text="Enter marks for 5 subjects (comma separated):", font=('Arial', 12), bg="#f0f8ff")
instruction_label.pack(pady=10)

marks_entry = tk.Entry(root, font=('Arial', 12), width=40, justify='center')
marks_entry.pack(pady=5)
marks_entry.insert(0, "85,90,75,80,95")  # Default sample values

bar_button = tk.Button(root, text="Show Bar Graph", command=show_bar_graph, width=25, height=2, bg="skyblue")
bar_button.pack(pady=5)

pie_button = tk.Button(root, text="Show Pie Chart", command=show_pie_chart, width=25, height=2, bg="lightgreen")
pie_button.pack(pady=5)

line_button = tk.Button(root, text="Show Line Chart", command=show_line_chart, width=25, height=2, bg="lightpink")
line_button.pack(pady=5)

exit_button = tk.Button(root, text="Exit", command=root.destroy, width=25, height=2, bg="lightgray")
exit_button.pack(pady=10)

root.mainloop()
