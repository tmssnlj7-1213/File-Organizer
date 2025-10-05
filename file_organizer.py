import os
import shutil

# Define your file categories and extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Audio": [".mp3", ".wav"],
    "Videos": [".mp4", ".mov", ".avi"],
}

def organize_files(folder_path):
    # Check if the folder exists
    if not os.path.exists(folder_path):
        print("Folder not found!")
        return

    # Create folders for categories if they don't exist
    for category in FILE_CATEGORIES:
        new_folder = os.path.join(folder_path, category)
        if not os.path.exists(new_folder):
            os.makedirs(new_folder)

    # Go through each file and move it
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Skip folders (so it doesn't move)
        if os.path.isdir(file_path):
            continue

        # Find which category the file belongs to
        file_ext = os.path.splitext(filename)[1].lower()
        moved = False

        for category, extensions in FILE_CATEGORIES.items():
            if file_ext in extensions:
                dest = os.path.join(folder_path, category, filename)
                shutil.move(file_path, dest)
                print(f"Moved {filename} → {category}")
                moved = True
                break

        if not moved:
            print(f"Skipped: {filename} (Unknown file type)")

# Main Program Loop
if __name__ == "__main__":
    while True:
        folder = input("\nEnter the path of the folder to organize: ").strip()
        organize_files(folder)

        again = input("\nWould you like to organize another folder? (yes/no): ").lower()
        if again != "yes":
            print("\n✨ Done organizing! Have a productive day!")
            break