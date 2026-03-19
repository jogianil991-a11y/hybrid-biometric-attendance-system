from flask import Flask, render_template, redirect, send_file
import os
import csv
import matplotlib.pyplot as plt
from collections import Counter
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# 🎤 Voice Attendance
@app.route('/voice_attendance')
def voice_attendance():
    os.system("python voice_recognize.py")
    return redirect('/')
@app.route('/register_face')
def register_face():
    os.system("python register.py")
    return redirect('/')
@app.route('/chart')
def chart():
    names = []

    try:
        with open("attendance.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) > 0:
                    names.append(row[0])
    except:
        pass

    count = Counter(names)

    students = list(count.keys())
    values = list(count.values())

    plt.figure()
    plt.bar(students, values)
    plt.xlabel("Students")
    plt.ylabel("Attendance Count")
    plt.title("Attendance Report")

    chart_path = "static/chart.png"
    plt.savefig(chart_path)
    plt.close()

    return render_template("chart.html", chart=chart_path)
@app.route('/recognize_face')
def recognize_face():
    os.system("python recognize.py")
    return redirect('/')

@app.route('/register_gait')
def register_gait():
    os.system("python gait_register.py")
    return redirect('/')

@app.route('/recognize_gait')
def recognize_gait():
    os.system("python gait_recognize.py")
    return redirect('/')
# 📊 Attendance Page
@app.route('/attendance')
def attendance():
    data = []
    try:
        with open("attendance.csv", "r") as f:
            reader = csv.reader(f)
            data = list(reader)
    except:
        data = []
    return render_template("attendance.html", data=data)

# 📥 Download CSV
@app.route('/download')
def download():
    return send_file("attendance.csv", as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)