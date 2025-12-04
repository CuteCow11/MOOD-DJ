import os

print("Searching for Spotify cache files...")


files_to_remove = [".spotipy_cache", ".cache", ".spotify_cache"]

found = False
for filename in os.listdir('.'):

    if filename.startswith(".cache") or filename in files_to_remove:
        try:
            os.remove(filename)
            print(f"✅ DELETED: {filename}")
            found = True
        except Exception as e:
            print(f"❌ Could not delete {filename}: {e}")

if found:
    print("\nSUCCESS! Now run main.py again.")
