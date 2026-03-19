import cv2
import os

dataset_path = "dataset"

if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

name = input("Enter student name: ")

cap = cv2.VideoCapture(0)
count = 0

print("Capturing face images... Look at camera")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Face Capture", frame)

    file_path = os.path.join(dataset_path, f"{name}_{count}.jpg")
    cv2.imwrite(file_path, frame)
    count += 1

    if cv2.waitKey(1) & 0xFF == ord('q') or count == 20:
        break

cap.release()
cv2.destroyAllWindows()

print("Face registration completed!")