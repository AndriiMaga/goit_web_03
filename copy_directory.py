from pathlib import Path
import shutil
import sys
import os
from typing import List
from concurrent.futures import ThreadPoolExecutor

script_name = Path(sys.argv[0]).name
if len(sys.argv) < 2:
    print(f"Usage: python {script_name} <source_dir> [target_dir]")
    sys.exit(1)

source_dir = sys.argv[1]
target_dir = sys.argv[2] if len(sys.argv) > 2 else "dist"

src = Path(source_dir)
dst = Path(target_dir)

if not src.exists() or not src.is_dir():
    print("Error: source directory does not exist or is not a folder.")
    sys.exit(1)


def processing_target_dir(dst: Path) -> Path:
    if dst.exists() and not dst.is_dir():
        print("Error: target path exists and is not a directory.")
        sys.exit(1)
    dst.mkdir(parents=True, exist_ok=True)
    return dst.resolve()


def walk_source(src: Path) -> List[Path]:
    result_list = []
    for root, dirs, file_names in os.walk(src):
        for el in file_names:
            result_list.append(Path(root, el))
    return result_list

def extension_name(path: Path) -> str:
    path = Path(path)
    suffix = path.suffix
    if not suffix:
        return "unknown"
    return suffix.lower().lstrip('.')

def ensure_subdir(dst: Path, src: Path):
    ext = extension_name(src)
    subdir = dst / ext
    subdir.mkdir(parents=True, exist_ok=True)
    return subdir

def copy_files(src_file: Path, dst_base: Path):
    src_file = Path(src_file)
    try:
        if not src_file.is_file():
            return
        ext_dir = ensure_subdir(dst_base, src_file)
        dest = ext_dir / src_file.name
        shutil.copy2(src_file, dest)
    except (PermissionError, FileNotFoundError, OSError) as e:
        print(f"Copy error: {src_file} -> {dest if 'dest' in locals() else dst_base}: {e}")


if __name__ == "__main__":
    dst = processing_target_dir(dst)
    files = walk_source(src)
    print(f"Was found {len(files)} files.")
    with ThreadPoolExecutor(max_workers=10) as executor:
        for file in files:
            executor.submit(copy_files, file, dst)
    print("Copying completed")