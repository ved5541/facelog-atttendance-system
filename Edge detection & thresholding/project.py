import cv2
import numpy as np
import mysql.connector
from datetime import datetime

# -------------------------------
# 1. Connect to MySQL Database
# -------------------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",       # apna MySQL username
    password="password",  # apna MySQL password
    database="facelog_db"
)
cursor = db.cursor()

# Table banane ke liye (run once)
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    timestamp DATETIME
)
""")

# -------------------------------
# 2. Load Haarcascade Model
# -------------------------------
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# -------------------------------
# 3. Define Registered Users (Demo)
# -------------------------------
# Real project me tum user ke faces DB ya model me store karoge
registered_users = {
    "ved": "ved_face.jpg",
    "saurav": "saurav_face.jpg"
}

# Preload reference faces
def load_reference_images():
    data = {}
    for name, path in registered_users.items():
        img = cv2.imread(path, 0)  # grayscale
        if img is None:
            continue
        img = cv2.resize(img, (200, 200))
        data[name] = img
    return data

reference_faces = load_reference_images()

# -------------------------------
# 4. Recognize Face Function (Template Matching Demo)
# -------------------------------
def recognize_face(face_gray):
    face_gray = cv2.resize(face_gray, (200, 200))
    min_score = 1e10
    identified_name = "Unknown"

    for name, ref_img in reference_faces.items():
        diff = cv2.absdiff(ref_img, face_gray)
        score = np.sum(diff)
        if score < min_score:
            min_score = score
            identified_name = name

    return identified_name

# -------------------------------
# 5. Start Webcam for Real-time Attendance
# -------------------------------
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        name = recognize_face(roi_gray)

        # Draw rectangle and name
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, name, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (36,255,12), 2)

        # If recognized, log attendance
        if name != "Unknown":
            timestamp = datetime.now()
            cursor.execute("INSERT INTO attendance (name, timestamp) VALUES (%s, %s)", (name, timestamp))
            db.commit()

    cv2.imshow("FaceLog - Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
db.close()
