import cv2
import mediapipe as mp
import csv
import os

# Initialize MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_drawing = mp.solutions.drawing_utils

# Open Camera
cap = cv2.VideoCapture(0)

name = input("Enter student name: ")

# Create dataset folder if not exists
if not os.path.exists("gait_dataset"):
    os.makedirs("gait_dataset")

file_path = f"gait_dataset/{name}.csv"

print("Walk naturally in front of camera...")
print("Press 'q' OR 'ESC' to stop recording")

with open(file_path, "w", newline="") as f:
    writer = csv.writer(f)

    # CSV Header
    writer.writerow([
        "left_hip_x", "right_hip_x",
        "left_knee_x", "right_knee_x"
    ])

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)

        if results.pose_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

            landmarks = results.pose_landmarks.landmark

            left_hip = landmarks[23].x
            right_hip = landmarks[24].x
            left_knee = landmarks[25].x
            right_knee = landmarks[26].x

            writer.writerow([
                left_hip,
                right_hip,
                left_knee,
                right_knee
            ])

        cv2.imshow("Gait Data Collection", frame)

        key = cv2.waitKey(1)

        # Exit conditions
        if key == ord('q') or key == 27:
            print("Stopping capture...")
            break

cap.release()
cv2.destroyAllWindows()

print("Gait data saved successfully!")
print("File saved at:", file_path)