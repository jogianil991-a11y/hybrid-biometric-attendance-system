import speech_recognition as sr
import csv
from datetime import datetime

recognizer = sr.Recognizer()

attendance_file = "attendance.csv"

print("🎤 Speak your name...")

with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

try:
    name = recognizer.recognize_google(audio)
    name = name.capitalize()

    print("Recognized:", name)

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with open(attendance_file, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, date, time, "Voice"])

    print(f"✅ Attendance marked for {name}")

except sr.UnknownValueError:
    print("❌ Could not understand audio")

except sr.RequestError:
    print("❌ API unavailable")