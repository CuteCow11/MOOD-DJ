
import cv2
from fer.fer import FER

detector = FER(mtcnn=False) 

def detect_emotion(frame):
    """
    Takes a video frame and returns the dominant emotion using FER.
    """
    try:
        result = detector.detect_emotions(frame)
        if result:
            top_face = result[0]
