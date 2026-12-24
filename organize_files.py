import shutil
from pathlib import Path

CATEGORIES = {
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Scripts": [".py", ".sh", ".bat", ".js"],
}

def organize_folder(target_dir: str) -> None:
    folder = Path(target_dir)
    if not folder.exists() or not folder.is_dir():
        print(f"Error: '{target_dir}' is not a valid directory.")
        return

    for item in folder.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            moved = False
            for category, extensions in CATEGORIES.items():
                if ext in extensions:
                    dest_dir = folder / category
                    dest_dir.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest_dir / item.name))
                    print(f"Moved: {item.name} -> {category}/")
                    moved = True
                    break
            if not moved:
                dest_dir = folder / "Others"
                dest_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(dest_dir / item.name))
                print(f"Moved: {item.name} -> Others/")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python organize_files.py <directory_path>")
    else:
        organize_folder(sys.argv[1])
