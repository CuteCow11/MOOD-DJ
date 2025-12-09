import spotipy
from spotipy.oauth2 import SpotifyOAuth
import random
import brain  

def setup_spotify():
    SPOTIPY_CLIENT_ID = "YOUR SPOTIPY_CLIENT_ID"         
    SPOTIPY_CLIENT_SECRET = "YOUR SPOTIPY_CLIENT_SECRET"
    SPOTIPY_REDIRECT_URI = "YOUR SPOTIPY_REDIRECT_URI"

    scope = "user-library-read playlist-modify-public user-top-read user-read-playback-state user-modify-playback-state"
    
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=SPOTIPY_CLIENT_ID,
        client_secret=SPOTIPY_CLIENT_SECRET,
        redirect_uri=SPOTIPY_REDIRECT_URI,
        scope=scope,
        open_browser=True,
        cache_path="token.txt"
    ))
    return sp

def get_user_seeds(sp):
    return []

def detect_emotion(detector, frame):
    try:
        analysis = detector.detect_emotions(frame)
        if analysis:
            return detector.top_emotion(frame)
    except:
        pass
    return None, None

def get_spotify_recommendations(sp, emotion):

    try:
        preferred_region = brain.get_best_region()
    except Exception as e:
        print(f"Brain Error: {e}. Defaulting to Hindi.")
        preferred_region = "hindi"

