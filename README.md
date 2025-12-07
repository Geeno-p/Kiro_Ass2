# Downloads Cleaner (Lazy Automation)

This project is a submission for the **Week 2: Lazy Automation** challenge. It automates the tedious task of organizing your Downloads folder (or any messy directory).

## Features
- Scans a directory for files.
- Categorizes files based on extensions (Images, Documents, Video, etc.).
- Moves files into corresponding subfolders.
- Handles duplicate filenames safely.

## Project Structure
- `src/cleaner.py`: The main automation script.
- `tests/generate_mess.py`: A helper script to create dummy files for testing.
- `.kiro/`: Contains context for the Kiro AI assistant.

## How to Use

### 1. Test it first
Run the generator to create a dummy "messy" folder:
```bash
python tests/generate_mess.py
```
This creates a `test_mess` folder with random files.

### 2. Run the Cleaner
Run the cleaner script targeting the test folder:
```bash
python src/cleaner.py test_mess
```
Check the `test_mess` folder to see the organized files!

### 3. Run on Real Folders
**Warning**: Always back up important data before running automation scripts on real folders.

```bash
python src/cleaner.py "C:/Path/To/Your/Downloads"
```
