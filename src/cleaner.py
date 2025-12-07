import os
import shutil
from pathlib import Path

# Configuration: File type mappings
FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".tiff", ".webp"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv", ".md"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".iso"},
    "Executables": {".exe", ".msi", ".bat", ".sh", ".apk", ".app"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".ts", ".json", ".xml", ".yaml", ".yml"},
}

OTHER_CATEGORY = "Others"

def organize_directory(target_dir, skip_confirmation=False):
    """
    Organizes files in the target directory into subfolders based on their extensions.
    
    Args:
        target_dir: Path to the directory to organize
        skip_confirmation: If True, skips the confirmation prompt (useful for testing)
    """
    path = Path(target_dir)
    
    if not path.exists():
        print(f"Error: Directory '{target_dir}' does not exist.")
        return

    print(f"Cleaning up: {path.absolute()}")
    
    # Get all files in the directory (excluding directories)
    files = [f for f in path.iterdir() if f.is_file()]
    
    if not files:
        print("Directory is empty or contains only folders.")
        return

    # Safety confirmation
    if not skip_confirmation:
        print(f"\nFound {len(files)} file(s) to organize.")
        response = input("Do you want to proceed? (yes/no): ").strip().lower()
        if response not in ['yes', 'y']:
            print("Operation cancelled.")
            return

    moved_count = 0
    
    for file in files:
        # Skip this script if it happens to be in the folder (though it shouldn't be)
        if file.name == "cleaner.py":
            continue
            
        extension = file.suffix.lower()
        destination_folder = OTHER_CATEGORY
        
        # Determine category
        for category, extensions in FILE_CATEGORIES.items():
            if extension in extensions:
                destination_folder = category
                break
        
        # Create destination directory if it doesn't exist
        dest_path = path / destination_folder
        dest_path.mkdir(exist_ok=True)
        
        # Move file
        try:
            new_location = dest_path / file.name
            # Handle duplicate names by appending a counter
            counter = 1
            while new_location.exists():
                stem = file.stem
                new_location = dest_path / f"{stem}_{counter}{extension}"
                counter += 1
                
            shutil.move(str(file), str(new_location))
            print(f"Moved: {file.name} -> {destination_folder}/")
            moved_count += 1
        except Exception as e:
            print(f"Error moving {file.name}: {e}")

    print(f"\nDone! Organized {moved_count} files.")

if __name__ == "__main__":
    import sys
    
    # Default to current directory if no argument provided, 
    # BUT for safety in this demo, we'll default to a 'test_mess' folder if it exists,
    # or ask for input.
    
    target = "test_mess"
    skip_confirmation = False
    
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        print("No directory specified.")
        print(f"Defaulting to '{target}' for safety/demo purposes.")
        # Skip confirmation for test folder since it's just for testing
        skip_confirmation = True
        
    organize_directory(target, skip_confirmation)
