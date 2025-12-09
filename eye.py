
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
            emotions = top_face['emotions']
            dominant_emotion = max(emotions, key=emotions.get)
            return dominant_emotion
            
        return None

    except Exception as e:
        print(f"⚠️ Vision Error: {e}")
        return None

