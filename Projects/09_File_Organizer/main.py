import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documents": {".pdf", ".docx", ".txt", ".md", ".csv", ".xlsx"},
    "Code": {".py", ".c", ".cpp", ".js", ".html", ".css"},
    "Archives": {".zip", ".tar", ".gz", ".rar"},
}

def organize(folder_path):
    target = Path(folder_path)
    if not target.is_dir():
        print("Invalid folder path.")
        return
    moved = 0
    for item in target.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            dest_name = "Others"
            for cat, exts in CATEGORIES.items():
                if ext in exts:
                    dest_name = cat
                    break
            dest_dir = target / dest_name
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_dir / item.name))
            moved += 1
    print(f"Organized {moved} files.")

if __name__ == "__main__":
    path = input("Enter folder path to organize: ").strip()
    organize(path)
