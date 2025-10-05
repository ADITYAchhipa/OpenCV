import cv2
import dlib
import pyautogui
import numpy as np

# Initialize dlib's face detector and create facial landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor('shape_predictor_68_face_landmarks.dat')

# Start the video capture
cap = cv2.VideoCapture(0)

screen_width, screen_height = pyautogui.size()

def get_gaze_point(eye_landmarks):
    left_point = (eye_landmarks[0].x, eye_landmarks[0].y)
    right_point = (eye_landmarks[3].x, eye_landmarks[3].y)
    center_top = (eye_landmarks[1].x, eye_landmarks[1].y)
    center_bottom = (eye_landmarks[4].x, eye_landmarks[4].y)

    hor_line = np.linalg.norm(np.array(right_point) - np.array(left_point))
    ver_line = np.linalg.norm(np.array(center_top) - np.array(center_bottom))

    gaze_ratio = hor_line / ver_line
    return gaze_ratio

def get_eye_region(landmarks, eye_points):
    region = np.array([(landmarks.part(point).x, landmarks.part(point).y) for point in eye_points])
    return region

while True:
    _, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    for face in faces:
        landmarks = predictor(gray, face)

        left_eye_region = get_eye_region(landmarks, range(36, 42))
        right_eye_region = get_eye_region(landmarks, range(42, 48))

        left_gaze_ratio = get_gaze_point(left_eye_region)
        right_gaze_ratio = get_gaze_point(right_eye_region)

        gaze_ratio = (left_gaze_ratio + right_gaze_ratio) / 2

        # Normalize and map to screen size
        gaze_x = int(screen_width * gaze_ratio)
        gaze_y = int(screen_height * gaze_ratio)

        # Move the cursor
        pyautogui.moveTo(gaze_x, gaze_y)

    cv2.imshow("Frame", frame)

    key = cv2.waitKey(1)
    if key == 27:  # Press Esc to exit
        break

cap.release()
cv2.destroyAllWindows()

