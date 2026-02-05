import os
import shutil
from pathlib import Path
import file_ops

def setup_test_env():
    os.makedirs("test_env/source", exist_ok=True)
    os.makedirs("test_env/dest", exist_ok=True)
    
    # Create dummy files
    Path("test_env/source/a.txt").touch()
    Path("test_env/source/b.pdf").touch()
    Path("test_env/source/c.txt").touch()
    Path("test_env/source/subfolder").mkdir(exist_ok=True)
    Path("test_env/source/subfolder/d.pdf").touch()

def cleanup_test_env():
    if Path("test_env").exists():
        shutil.rmtree("test_env")

def test_search():
    print("Testing Search...")
    files = file_ops.list_files("test_env/source", ".pdf")
    assert len(files) == 2, f"Expected 2 PDFs, found {len(files)}"
    print("Search passed.")

def test_move():
    print("Testing Move...")
    files = file_ops.list_files("test_env/source", ".pdf")
    file_ops.move_files(files, "test_env/dest")
    
    remaining = file_ops.list_files("test_env/source", ".pdf")
    assert len(remaining) == 0, "Source should be empty of PDFs"
    
    moved = file_ops.list_files("test_env/dest", ".pdf")
    assert len(moved) == 2, f"Destination should have 2 PDFs, found {len(moved)}"
    print("Move passed.")

if __name__ == "__main__":
    try:
        cleanup_test_env()
        setup_test_env()
        test_search()
        test_move()
        print("ALL TESTS PASSED")
    except Exception as e:
        print(f"TEST FAILED: {e}")
    finally:
        cleanup_test_env()
