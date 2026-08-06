# 📂 Python File Organizer

A beginner-friendly Python automation project that automatically organizes files into folders based on their file extensions.

## ✨ Features

* Automatically scans files inside the `sample_files` folder.
* Organizes files by their extensions.
* Creates destination folders automatically if they don't exist.
* Moves files into their respective folders.
* Places unknown file types into an `Others` folder.
* Displays a summary of the number of files organized.

## 📁 Supported File Types

| Extension           | Destination Folder |
| ------------------- | ------------------ |
| `.png`, `.jpg`      | Images             |
| `.pdf`, `.txt`      | Documents          |
| `.mp3`              | Audio              |
| `.mp4`              | Videos             |
| `.py`               | Python Files       |
| `.pptx`             | PowerPoint Files   |
| Any other extension | Others             |

## 🛠 Technologies Used

* Python 3
* `pathlib`
* `shutil`

## 📂 Project Structure

```text
python-file-organizer/
│
├── main.py
├── sample_files/
├── images/
├── documents/
├── audio/
├── Videos/
├── Python Files/
├── PowerPoint Files/
├── Others/
└── README.md
```

## 🚀 How to Run

1. Clone the repository.

```bash
git clone https://github.com/<your-username>/python-file-organizer.git
```

2. Navigate to the project folder.

```bash
cd python-file-organizer
```

3. Add your test files to the `sample_files` folder.

4. Run the script.

```bash
python main.py
```

## 📌 Example Output

```text
✅ Moved photo.jpg → images
✅ Moved resume.pdf → documents
✅ Moved song.mp3 → audio
✅ Moved presentation.pptx → PowerPoint Files
✅ Moved project.xyz → Others

Total files organized: 5
```

## 🎯 What I Learned

This project helped me practice:

* File handling in Python
* Working with `pathlib`
* Using dictionaries for categorization
* Loops and conditional statements
* Automating repetitive tasks
* Creating folders and moving files with Python

## 🌱 Future Improvements

* Allow users to choose any folder to organize.
* Support more file extensions.
* Detect and handle duplicate filenames.
* Add logging for organized files.
* Build a simple graphical interface (GUI).

---

**This is my first Python automation project, built to strengthen my Python fundamentals and problem-solving skills while learning real-world automation.**
