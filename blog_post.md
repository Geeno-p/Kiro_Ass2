# Lazy Automation: How I Tamed My Downloads Folder with Python

**"I hate organizing my Downloads folder, so I built this."**

We've all been there. You need to find that one PDF you downloaded last week, but your Downloads folder is a chaotic abyss of 500 files—images, installers, zips, and random documents all mixed together. It's a digital junk drawer.

For the **Week 2: Lazy Automation** challenge, I decided to fix this once and for all. I built a simple yet powerful Python script to automatically sort my files into neat categories.

## The Problem
Manually dragging and dropping files is:
1.  **Boring**: It's repetitive click-work.
2.  **Time-consuming**: It takes away focus from real work.
3.  **Never-ending**: The moment you clean it, it starts getting messy again.

## The Solution
I wrote a Python script (`cleaner.py`) that acts as a digital housekeeper. It scans a target directory, identifies files by their extension, and moves them into labeled subfolders like `Images`, `Documents`, and `Installers`.

### How It Works
The script uses a dictionary to map file extensions to categories:

```python
FILE_CATEGORIES = {
    "Images": {".jpg", ".png", ".gif"},
    "Documents": {".pdf", ".docx", ".txt"},
    # ... and so on
}
```

It then iterates through the directory using `pathlib`, checks each file's extension, and moves it using `shutil`.

### Kiro's Role
I used **Kiro**, an AI coding assistant, to accelerate the development.
-   **Planning**: Kiro helped me brainstorm ideas and settled on the "Downloads Cleaner" as a high-impact, low-effort win.
-   **Scaffolding**: Kiro set up the entire project structure, including a `tests/` folder with a script to generate dummy files for safe testing.
-   **Implementation**: Kiro wrote the core logic, ensuring edge cases like duplicate filenames were handled (e.g., renaming `image.jpg` to `image_1.jpg` instead of overwriting).

## The Result
Now, I can run a single command:
```bash
python src/cleaner.py
```
And my folder goes from chaos to order in seconds.

## Code Snippet
Here's the core logic that does the heavy lifting:

```python
for file in files:
    extension = file.suffix.lower()
    destination_folder = "Others"
    
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            destination_folder = category
            break
    
    dest_path = path / destination_folder
    dest_path.mkdir(exist_ok=True)
    shutil.move(str(file), str(dest_path / file.name))
```

## Conclusion
Automation doesn't have to be complex to be useful. With less than 100 lines of Python, I've saved myself from ever having to manually organize my Downloads folder again.

*Check out the full code on [GitHub Repository Link].*
