# Rename, Copy, Delete file using os module (short version).

import os
import shutil


def file_operations():
    """Demonstrate rename, copy, and delete operations."""
    # Create
    open("original.txt", "w").write("This is test")
    print("Created: original.txt")

    # Copy
    shutil.copy("original.txt", "copy.txt")
    print("Copied: copy.txt")

    # Rename
    os.rename("copy.txt", "renamed_backup.txt")
    print("Renamed: copy.txt → renamed_backup.txt")
    print("Files:", [f for f in os.listdir(".") if f.endswith(".txt")])

    # Delete
    os.remove("original.txt")
    print("Deleted: original.txt")
    print("After delete:", [f for f in os.listdir(".") if f.endswith(".txt")])

    # Cleanup
    if os.path.exists("renamed_backup.txt"):
        os.remove("renamed_backup.txt")


if __name__ == "__main__":
    file_operations()
