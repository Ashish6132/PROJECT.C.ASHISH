import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime

FILE_NAME = "student_data.csv"

# ---------- FILE SETUP ----------
def init_file():
    try:
        with open(FILE_NAME, "x", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Date", "Attendance", "Money", "Assignments",
                "Sleep", "Screen", "Exercise"
            ])
    except FileExistsError:
        pass

# ---------- SAVE DATA ----------
def save_data():
    try:
        date = datetime.now().strftime("%Y-%m-%d")

        data = [
            date,
            float(attendance_entry.get()),
            float(money_entry.get()),
            int(assignments_entry.get()),
            float(sleep_entry.get()),
            float(screen_entry.get()),
            int(exercise_entry.get())
        ]

        with open(FILE_NAME, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(data)

        messagebox.showinfo("Success", "Data Saved Successfully!")
        clear_fields()

    except:
        messagebox.showerror("Error", "Invalid Input!")

# ---------- CLEAR INPUT ----------
def clear_fields():
    attendance_entry.delete(0, tk.END)
    money_entry.delete(0, tk.END)
    assignments_entry.delete(0, tk.END)
    sleep_entry.delete(0, tk.END)
    screen_entry.delete(0, tk.END)
    exercise_entry.delete(0, tk.END)

# ---------- ANALYZE ----------
def analyze():
    try:
        with open(FILE_NAME, "r") as f:
            reader = list(csv.reader(f))
            last = reader[-1]

            attendance = float(last[1])
            money = float(last[2])
            assignments = int(last[3])
            sleep = float(last[4])
            screen = float(last[5])
            exercise = int(last[6])

            result = "📊 Risk Report:\n\n"

            result += "Attendance: " + ("⚠️ Low\n" if attendance < 75 else "✅ Safe\n")
            result += "Budget: " + ("⚠️ Low Money\n" if money < 500 else "✅ Safe\n")
            result += "Assignments: " + ("⚠️ Too Many\n" if assignments > 3 else "✅ OK\n")
            result += "Sleep: " + ("⚠️ Low\n" if sleep < 6 else "✅ Good\n")
            result += "Screen Time: " + ("⚠️ High\n" if screen > 6 else "✅ Normal\n")
            result += "Exercise: " + ("⚠️ Low\n" if exercise < 30 else "✅ Good\n")

            messagebox.showinfo("Analysis", result)

    except:
        messagebox.showerror("Error", "No data available!")

# ---------- GUI ----------
root = tk.Tk()
root.title("Student Survival Risk Analyzer")
root.geometry("400x500")

init_file()

# Labels & Entries
tk.Label(root, text="Attendance (%)").pack()
attendance_entry = tk.Entry(root)
attendance_entry.pack()

tk.Label(root, text="Money Left").pack()
money_entry = tk.Entry(root)
money_entry.pack()

tk.Label(root, text="Pending Assignments").pack()
assignments_entry = tk.Entry(root)
assignments_entry.pack()

tk.Label(root, text="Sleep Hours").pack()
sleep_entry = tk.Entry(root)
sleep_entry.pack()

tk.Label(root, text="Screen Time (hrs)").pack()
screen_entry = tk.Entry(root)
screen_entry.pack()

tk.Label(root, text="Exercise (minutes)").pack()
exercise_entry = tk.Entry(root)
exercise_entry.pack()

# Buttons
tk.Button(root, text="Save Data", command=save_data, bg="green", fg="white").pack(pady=10)
tk.Button(root, text="Analyze Risk", command=analyze, bg="blue", fg="white").pack(pady=10)
tk.Button(root, text="Exit", command=root.quit, bg="red", fg="white").pack(pady=10)

root.mainloop()