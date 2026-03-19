import cv2
import mediapipe as mp
import pandas as pd
import pickle
import numpy as np

# Load trained model
with open("gait_model.pkl", "rb") as f:
    model = pickle.load(f)

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

data = []

print("Walk in front of camera... Press q to stop")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(rgb)

    if results.pose_landmarks:
        landmarks = results.pose_landmarks.landmark

        left_hip = landmarks[23].x
        right_hip = landmarks[24].x
        left_knee = landmarks[25].x
        right_knee = landmarks[26].x

        data.append([left_hip, right_hip, left_knee, right_knee])

        mp_draw.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

    cv2.imshow("Gait Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Predict after capturing
if len(data) > 0:
    df = pd.DataFrame(data)
    features = df.mean().values.reshape(1, -1)
    prediction = model.predict(features)
    print("Recognized Person:", prediction[0])
else:
    print("No walking data captured")