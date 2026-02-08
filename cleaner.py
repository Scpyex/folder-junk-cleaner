import os
import json
import shutil

with open("config.json", "r") as f:
    config = json.load(f)

TARGET_FOLDER = config["target_folder"]
DELETE_FILES = config["delete_files"]
DELETE_EXTENSIONS = config["delete_extensions"]
DELETE_FOLDERS = config["delete_folders"]
DELETE_EMPTY_FILES = config["delete_empty_files"]

def clean_folder():
    if not os.path.exists(TARGET_FOLDER):
        print("Target folder not found.")
        return

    removed = 0

    for root, dirs, files in os.walk(TARGET_FOLDER):
        for file in files:
            file_path = os.path.join(root, file)

            if file in DELETE_FILES:
                os.remove(file_path)
                removed += 1

            elif any(file.endswith(ext) for ext in DELETE_EXTENSIONS):
                os.remove(file_path)
                removed += 1

            elif DELETE_EMPTY_FILES and os.path.getsize(file_path) == 0:
                os.remove(file_path)
                removed += 1

        for folder in dirs:
            if folder in DELETE_FOLDERS:
                shutil.rmtree(os.path.join(root, folder))
                removed += 1

    print(f"Cleanup completed. Removed {removed} junk items.")

if __name__ == "__main__":
    clean_folder()
