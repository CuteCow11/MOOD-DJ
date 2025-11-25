import json
import os
import random

DATA_FILE = "brain_data.json"


DEFAULT_DATA = {
    "banned_song_ids": [],
    "region_scores": {
        "hindi": 10,
        "english": 10,
        "punjabi": 10,
        "korean": 10
    },
    "current_region": "hindi",
    "total_songs_played": 0
}

def load_brain():
    """Loads data. Handles missing files gracefully."""
    if not os.path.exists(DATA_FILE):
        return DEFAULT_DATA.copy()
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)

