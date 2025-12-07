import os
from pathlib import Path
import random

def create_mess(target_dir="test_mess"):
    """
    Creates a directory filled with empty dummy files of various types.
    """
    path = Path(target_dir)
    path.mkdir(exist_ok=True)
    
    print(f"Creating mess in: {path.absolute()}")
    
    file_types = [
        ("report", ".pdf"), ("vacation", ".jpg"), ("setup", ".exe"), 
        ("song", ".mp3"), ("movie", ".mp4"), ("notes", ".txt"), 
        ("archive", ".zip"), ("logo", ".png"), ("data", ".csv"),
        ("script", ".py"), ("unknown", ".xyz")
    ]
    
    for i in range(20):
        name, ext = random.choice(file_types)
        filename = f"{name}_{i}{ext}"
        file_path = path / filename
        
        # Create empty file
        with open(file_path, "w") as f:
            f.write("This is a dummy file.")
            
        print(f"Created: {filename}")
        
    print("\nMess created! Run the cleaner script to organize it.")

if __name__ == "__main__":
    create_mess()
