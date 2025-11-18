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
