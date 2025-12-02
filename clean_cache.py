import os

print("Searching for Spotify cache files...")


files_to_remove = [".spotipy_cache", ".cache", ".spotify_cache"]

found = False
for filename in os.listdir('.'):

