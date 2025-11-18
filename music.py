import spotipy
from spotipy.oauth2 import SpotifyOAuth
import random
import brain  

def setup_spotify():
    SPOTIPY_CLIENT_ID = "YOUR SPOTIPY_CLIENT_ID"         
    SPOTIPY_CLIENT_SECRET = "YOUR SPOTIPY_CLIENT_SECRET"
    SPOTIPY_REDIRECT_URI = "YOUR SPOTIPY_REDIRECT_URI"

    scope = "user-library-read playlist-modify-public user-top-read user-read-playback-state user-modify-playback-state"
    
