"""
Python File Organizer

This script automatically organizes files into folders
based on their file extensions.
"""

from pathlib import Path
import shutil

folder = Path("sample_files")


categories = {
    ".png" : "images",
    ".jpg" : "images",
    ".pdf" : "documents",
    ".mp3" : "audio",
    ".txt" : "documents",
    ".py" : "Python files",
    ".mp4" : "Videos",
    ".pptx" : "PowerPoint files",
}

files_moved = 0
# Loop through all items inside the sample_files folder

for item in folder.iterdir():

# Check if the current item is a file

    if item.is_file():

        # Get the file extension

        extension = item.suffix.lower()
        if extension in categories:
            destination = categories[extension]
            
        else:
            destination = "Others"
            
            # Create the destination folder if it doesn't exist

        destination_folder = Path(destination)
        destination_folder.mkdir(exist_ok=True)

            # Move the file

        shutil.move(item,destination_folder)
        files_moved += 1
        print(f"✅ Moved {item.name} → {destination}")
if files_moved == 0:
    print("No files to organize.")
else:
    print(f"🎉 Successfully organized {files_moved} file(s).")


            


            

