# file_organizer.py
"""
Organize files in a folder into subfolders by extension.
Example: images -> .png .jpg, documents -> .pdf .docx
"""
import os
from pathlib import Path
import shutil

# default mapping: folder name -> extensions
DEFAULT_MAP = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
    "Code": [".py", ".js", ".java", ".cpp", ".c", ".cs"],
    "Audio": [".mp3", ".wav", ".ogg"],
    "Videos": [".mp4", ".mkv", ".mov"]
}

def organize_folder(target_folder, mapping=None, dry_run=True):
    """Organize files into subfolders based on extension.
    - target_folder: path string
    - mapping: dict override of DEFAULT_MAP
    - dry_run: if True, only print actions, do not move
    Returns list of actions performed or planned.
    """
    mapping = mapping or DEFAULT_MAP
    p = Path(target_folder)
    if not p.exists():
        raise FileNotFoundError(f"Folder not found: {target_folder}")
    actions = []
    for item in p.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            moved = False
            for folder_name, ext_list in mapping.items():
                if ext in ext_list:
                    dest_dir = p / folder_name
                    dest_dir.mkdir(exist_ok=True)
                    dest = dest_dir / item.name
                    actions.append((str(item), str(dest)))
                    if not dry_run:
                        shutil.move(str(item), str(dest))
                    moved = True
                    break
            if not moved:
                # files with unknown extension go to 'Others'
                dest_dir = p / "Others"
                dest_dir.mkdir(exist_ok=True)
                dest = dest_dir / item.name
                actions.append((str(item), str(dest)))
                if not dry_run:
                    shutil.move(str(item), str(dest))
    return actions

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Organize a folder by file types")
    parser.add_argument("folder", help="Target folder to organize")
    parser.add_argument("--run", action="store_true", help="Actually move files")
    args = parser.parse_args()
    planned = organize_folder(args.folder, dry_run=not args.run)
    print("Planned / Performed moves:")
    for src,dst in planned:
        print(f"{src} -> {dst}")
