import cv2
import os
# Student name (change later if needed)
student_name = "mahendra"

# Create dataset folder
dataset_path = os.path.join("dataset", student_name)
os.makedirs(dataset_path, exist_ok=True)

# Load Haarcascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Open camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not opened")
    exit()

print("📸 Camera opened")
print("👉 Look at the camera. Press Q to stop.")

img_count = 0
max_images = 30   # number of face images to save

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in faces:
        img_count += 1
        face_img = gray[y:y+h, x:x+w]

        # Save face image
        img_path = os.path.join(dataset_path, f"{img_count}.jpg")
        cv2.imwrite(img_path, face_img)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(
            frame,
            f"Image {img_count}/{max_images}",
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    cv2.imshow("Face Registration", frame)

    # Stop when enough images collected
    if img_count >= max_images:
        print("✅ Face images collected successfully")
        break

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
