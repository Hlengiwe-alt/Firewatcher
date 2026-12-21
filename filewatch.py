"""
FileWatch - Week 1: File Integrity Monitor
Calculates cryptographic hashes for files in your own test_folder.
Only use this tool on files and folders you own or have permission to test.
"""

import hashlib
from pathlib import Path
import argparse

# The test folder sits beside this Python script.
PROJECT_FOLDER = Path(__file__).resolve().parent
TEST_FOLDER = PROJECT_FOLDER / "test_folder"
CHUNK_SIZE = 4096


def hash_file(file_path, algorithm="sha256"):
    """Return the selected cryptographic hash for one file."""
    hasher = hashlib.new(algorithm)

    # "rb" means read in binary mode, which works for any file type.
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(CHUNK_SIZE)
            if not chunk:
                break
            hasher.update(chunk)

    return hasher.hexdigest()


def main():
    parser = argparse.ArgumentParser(
        description="Calculate hashes for files in your own test_folder."
    )
    parser.add_argument(
        "--algorithm",
        choices=("sha256", "sha1"),
        default="sha256",
        help="Hash algorithm to use (default: sha256)."
    )
    args = parser.parse_args()

    if not TEST_FOLDER.exists():
        print(f"Test folder not found: {TEST_FOLDER}")
        print("Create a folder named 'test_folder' beside this script.")
        return

    files = sorted(path for path in TEST_FOLDER.iterdir() if path.is_file())

    if not files:
        print("No files found. Add some small test files to test_folder.")
        return

    print(f"FileWatch - {args.algorithm.upper()} file hashes")
    print(f"Scanning your own test folder: {TEST_FOLDER}")
    print("-" * 65)

    for file_path in files:
        try:
            file_hash = hash_file(file_path, args.algorithm)
            print(f"File: {file_path.name}")
            print(f"Hash: {file_hash}")
            print("-" * 65)
        except (OSError, PermissionError) as error:
            print(f"Could not read {file_path.name}: {error}")
            print("-" * 65)


if __name__ == "__main__":
    main()
