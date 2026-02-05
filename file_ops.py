import os
import shutil
from pathlib import Path

def list_files(root_dir, extension=None, recursive=True):
    """
    List files in a directory, optionally filtering by extension.
    If recursive is True, walks through subdirectories.
    """
    files_found = []
    root_path = Path(root_dir)
    
    if not root_path.exists():
        return f"Error: Directory '{root_dir}' does not exist."

    if recursive:
        for root, _, files in os.walk(root_path):
            for file in files:
                if extension:
                    if file.lower().endswith(extension.lower()):
                        files_found.append(os.path.join(root, file))
                else:
                    files_found.append(os.path.join(root, file))
    else:
        for file in os.listdir(root_path):
            if os.path.isfile(os.path.join(root_path, file)):
                 if extension:
                    if file.lower().endswith(extension.lower()):
                        files_found.append(os.path.join(root_path, file))
                 else:
                    files_found.append(os.path.join(root_path, file))
    
    return files_found

def move_files(file_paths, destination_folder):
    """
    Moves a list of files to the destination folder.
    Creates the destination folder if it doesn't exist.
    """
    dest_path = Path(destination_folder)
    dest_path.mkdir(parents=True, exist_ok=True)
    
    results = []
    for file_path in file_paths:
        try:
            filename = os.path.basename(file_path)
            shutil.move(file_path, dest_path / filename)
            results.append(f"Moved: {file_path}")
        except Exception as e:
            results.append(f"Failed to move {file_path}: {e}")
            
    return results

def count_files(root_dir, extension=None):
    """Counts files matching criteria."""
    files = list_files(root_dir, extension)
    if isinstance(files, list):
        return len(files)
    return files # return error string
