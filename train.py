import cv2
import os
import numpy as np
from PIL import Image

dataset_path = "dataset"

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []
label_map = {}
current_id = 0

for image_name in os.listdir(dataset_path):
    image_path = os.path.join(dataset_path, image_name)

    name = image_name.split('_')[0]   # Extract name (Anil)

    if name not in label_map:
        label_map[name] = current_id
        current_id += 1

    label_id = label_map[name]

    gray_image = Image.open(image_path).convert('L')
    image_np = np.array(gray_image, 'uint8')

    faces.append(image_np)
    labels.append(label_id)

recognizer.train(faces, np.array(labels))

if not os.path.exists("trainer"):
    os.makedirs("trainer")

recognizer.save("trainer/trainer.yml")

print("Training completed successfully!")
print("Label Mapping:", label_map)