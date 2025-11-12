import os
import shutil
import time

def remove_pycache(directory):
    removed = []
    errors = []
    
    for root, dirs, files in os.walk(directory):
        for dir_name in dirs:
            if dir_name == '__pycache__':
                pycache_path = os.path.join(root, dir_name)
                try:
                    shutil.rmtree(pycache_path)
                    removed.append(pycache_path)
                    print(f"✓ Removed: {pycache_path}")
                except Exception as e:
                    errors.append((pycache_path, str(e)))
                    print(f"✗ Failed: {pycache_path} - {e}")
        
        for file_name in files:
            if file_name.endswith('.pyc'):
                pyc_path = os.path.join(root, file_name)
                try:
                    os.remove(pyc_path)
                    removed.append(pyc_path)
                    print(f"✓ Removed: {pyc_path}")
                except Exception as e:
                    errors.append((pyc_path, str(e)))
                    print(f"✗ Failed: {pyc_path} - {e}")
    
    print(f"\n{'='*50}")
    print(f"Removed {len(removed)} items")
    print(f"Failed {len(errors)} items")
    print(f"{'='*50}")
    
    if errors:
        print("\nPlease close all Python processes and try again.")

if __name__ == "__main__":
    remove_pycache('.')