import sounddevice as sd
from scipy.io.wavfile import write
import os

fs = 44100  # sample rate
seconds = 3

name = input("Enter your name: ")

if not os.path.exists("voice_dataset"):
    os.makedirs("voice_dataset")

print("🎤 Speak now...")

recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

file_path = f"voice_dataset/{name}.wav"
write(file_path, fs, recording)

print("✅ Voice registered successfully!")