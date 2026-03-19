import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import os
import csv
from datetime import datetime
import librosa

fs = 44100
seconds = 3

print("🎤 Speak for attendance...")

recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

write("temp.wav", fs, recording)

# -------- FEATURE EXTRACTION --------
def extract_features(file):
    audio, sr = librosa.load(file, sr=None)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
    return np.mean(mfcc.T, axis=0)

def compare_audio(file1, file2):
    f1 = extract_features(file1)
    f2 = extract_features(file2)
    return np.linalg.norm(f1 - f2)

best_match = None
best_score = 0

for file in os.listdir("voice_dataset"):
    if file.endswith(".wav"):
        score = compare_audio("temp.wav", f"voice_dataset/{file}")
        print(file, "Score:", score)

        if best_score == 0 or score < best_score:
            best_score = score
            best_match = file.split(".")[0]

THRESHOLD = 50

if best_score < THRESHOLD:
    name = best_match
    print("✅ Recognized:", name)

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    # Prevent duplicate (same run)
    already = set()
    if os.path.exists("attendance.csv"):
        with open("attendance.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    already.add(row[0])

    if name not in already:
        with open("attendance.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, date, time, "Voice"])

        print("📄 Attendance marked!")
    else:
        print("⚠ Already marked today")

else:
    print("❌ Voice not recognized")

if os.path.exists("temp.wav"):
    os.remove("temp.wav")