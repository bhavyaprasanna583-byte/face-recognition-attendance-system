import cv2
import numpy as np
import os

# Dataset directory
dataset_path = "dataset"

# Prepare data
faces = []
labels = []
label_dict = {}
current_label = 0

for person_name in os.listdir(dataset_path):
    person_path = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_path):
        continue

    label_dict[current_label] = person_name

    for image_name in os.listdir(person_path):
        image_path = os.path.join(person_path, image_name)

        gray_img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        gray_img = cv2.resize(gray_img, (100,100))

        if gray_img is None:
            continue

        faces.append(gray_img)
        labels.append(current_label)

    current_label += 1
    print(faces[0].shape)
    print(faces[-1].shape)

faces = np.array(faces)
labels = np.array(labels)

# Create LBPH recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

# Train model
recognizer.train(faces, labels)

# Save trained model
recognizer.save("face_trained_model.yml")

# Save label mapping
np.save("labels.npy", label_dict)

print("✅ Face model trained and saved successfully")
