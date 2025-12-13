import cv2
from fer.fer import FER
import time
import os

try:
    import music 
except ImportError:
    print("WARNING: 'music.py' not found.")
    exit()

def run_app():
    print("--- MOOD DJ IS READY ---")
    
 
    try:
        sp_client = music.setup_spotify()
        user = sp_client.current_user()
        print(f"Logged in as: {user['display_name']}")
    except:
        print("Login failed. Delete token.txt and try again.")
        return

    detector = FER(mtcnn=True) 
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("ERROR: No webcam.")
        return

    print("Press 's' to SKIP/TRAIN. Press 'q' to QUIT.")

    while True:
        ret, frame = cap.read()
        if not ret: break
        frame = cv2.flip(frame, 1)


        try:
            emotion, score = music.detect_emotion(detector, frame) if hasattr(music, 'detect_emotion') else detector.top_emotion(frame)
        except:
            emotion = None

