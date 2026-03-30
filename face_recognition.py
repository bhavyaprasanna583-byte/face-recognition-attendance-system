import cv2
import numpy as np
import os
from datetime import datetime

# Load face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("face_trained_model.yml")

# Load label names
label_dict = np.load("labels.npy", allow_pickle=True).item()

# Load Haarcascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Attendance file
attendance_file = "attendance.csv"

if not os.path.exists(attendance_file):
    with open(attendance_file, "w") as f:
        f.write("Name,Date,Time\n")

# Open camera
cap = cv2.VideoCapture(0)

print("🎥 Camera started. Press Q to exit.")

marked_names = set()

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in faces:
        face_img = gray[y:y+h, x:x+w]

        label, confidence = recognizer.predict(face_img)

        if confidence < 70:   # lower = more confident
            name = label_dict[label]

            if name not in marked_names:
                now = datetime.now()
                date = now.strftime("%Y-%m-%d")
                time = now.strftime("%H:%M:%S")

                with open(attendance_file, "a") as f:
                    f.write(f"{name},{date},{time}\n")

                marked_names.add(name)

            text = f"{name} ({round(confidence, 1)})"
            color = (0, 255, 0)
        else:
            text = "Unknown"
            color = (0, 0, 255)

        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(
            frame, text, (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2
        )

    cv2.imshow("Face Recognition & Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
