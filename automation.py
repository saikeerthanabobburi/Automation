# File Automation Program

import os
import shutil

# Get the folder where automation.py is located
base_folder = os.path.dirname(os.path.abspath(__file__))

# Define source and destination folders
source_folder = os.path.join(base_folder, "source_folder")
destination_folder = os.path.join(base_folder, "destination_folder")

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Check if source folder exists
if not os.path.exists(source_folder):
    print("Source folder does not exist.")
    exit()

# Move files from source to destination
files_moved = 0

for filename in os.listdir(source_folder):
    source_path = os.path.join(source_folder, filename)
    destination_path = os.path.join(destination_folder, filename)

    if os.path.isfile(source_path):
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename}")
        files_moved += 1

print("\n====================================")
print("       FILE AUTOMATION COMPLETED")
print("====================================")
print(f"Files moved: {files_moved}")
print(f"From: {source_folder}")
print(f"To:   {destination_folder}")