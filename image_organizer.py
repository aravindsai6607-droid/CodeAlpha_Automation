import os
import shutil

# Source folder
source_folder = "images"

# Destination folder
destination_folder = "JPG_Images"

print("================================")
print("       IMAGE ORGANIZER")
print("================================")

# Check source folder
if os.path.exists(source_folder):

    # Create destination folder
    os.makedirs(destination_folder, exist_ok=True)

    files = os.listdir(source_folder)

    moved_files = 0

    # Find and move JPG images
    for file in files:

        if file.lower().endswith(".jpg"):

            source_path = os.path.join(source_folder, file)

            destination_path = os.path.join(destination_folder, file)

            shutil.move(source_path, destination_path)

            print(file, "moved successfully!")

            moved_files += 1

    print("\nAutomation completed!")
    print("Total JPG files moved:", moved_files)

else:

    print("Images folder does not exist!")