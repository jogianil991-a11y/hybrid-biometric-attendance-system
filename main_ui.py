import tkinter as tk
import os

def run_register():
    os.system("python register.py")

def run_train():
    os.system("python train.py")

def run_recognize():
    os.system("python recognize.py")

def run_gait_register():
    os.system("python gait_register.py")

def run_gait_recognize():
    os.system("python gait_recognize.py")

def open_attendance():
    os.system("start attendance.csv")

root = tk.Tk()
root.title("Hybrid Attendance System")
root.geometry("400x400")

title = tk.Label(root, text="Hybrid Attendance System", font=("Arial", 16))
title.pack(pady=20)

btn1 = tk.Button(root, text="Register Face", width=25, command=run_register)
btn1.pack(pady=5)

btn2 = tk.Button(root, text="Train Face Model", width=25, command=run_train)
btn2.pack(pady=5)

btn3 = tk.Button(root, text="Recognize Face", width=25, command=run_recognize)
btn3.pack(pady=5)

btn4 = tk.Button(root, text="Register Gait", width=25, command=run_gait_register)
btn4.pack(pady=5)

btn5 = tk.Button(root, text="Recognize Gait", width=25, command=run_gait_recognize)
btn5.pack(pady=5)

btn6 = tk.Button(root, text="View Attendance", width=25, command=open_attendance)
btn6.pack(pady=20)

root.mainloop()