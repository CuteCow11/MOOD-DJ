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
    
