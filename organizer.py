import os
import shutil

source_folder = r"C:\Users\manib\Downloads"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}

for folder_name in file_types:
    folder_path = os.path.join(source_folder, folder_name)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file)

    if os.path.isfile(file_path):
        extension = os.path.splitext(file)[1].lower()

        for folder_name, extensions in file_types.items():
            if extension in extensions:
                destination = os.path.join(source_folder, folder_name, file)
                shutil.move(file_path, destination)
                print(f"Moved: {file} -> {folder_name}")
                break

print("File organization completed!")