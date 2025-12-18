import cv2
import face_recognition
import os
import time

# Load known face
KNOWN_FACE_DIR = "known_faces"
KNOWN_NAME = "Yaswanthini"
image_path = os.path.join(KNOWN_FACE_DIR, "yaswanthini.jpg")

known_image = face_recognition.load_image_file(image_path)
known_encoding = face_recognition.face_encodings(known_image)[0]

# Start webcam
video_capture = cv2.VideoCapture(0)
print("🔐 Starting Face Lock... Please look at the camera.")
time.sleep(2)

ret, frame = video_capture.read()

# Slightly less aggressive resizing
small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

# Step 1: Detect faces
face_locations = face_recognition.face_locations(rgb_small_frame)
print(f"📸 Detected {len(face_locations)} face(s).")

# Step 2: Extract encodings
face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

if len(face_encodings) == 0:
    print("⚠️ No face detected. Try again.")
else:
    match_found = False
    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces([known_encoding], face_encoding)
        if True in matches:
            print(f"✅ Access Granted: {KNOWN_NAME}")
            match_found = True
            break

    if not match_found:
        print("❌ Access Denied: Unknown Face")

video_capture.release()
cv2.destroyAllWindows()
print("🔒 Face Lock Completed.")
