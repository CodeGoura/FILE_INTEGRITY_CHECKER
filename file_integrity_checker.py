"""FILE INTEGRITY CHECKER
Monitors file changes by computing and comparing hash values.

"""
import argparse
import hashlib
import json
import os
import sys

HASH_FILE = "file_hashes.json"


def calculate_hash(file_path):
    """Calculate SHA256 hash of a file.
    
    Args:
        file_path: Path to the file to hash.
        
    Returns:
        Hexadecimal hash string or None if file cannot be read.
    """
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except OSError:
        return None


def save_hashes(folder_path):
    """Create baseline hashes for all files in the given folder and save to HASH_FILE.

    Args:
        folder_path (str): Path to the folder to hash.

    Returns:
        int: 0 on success, 1 on error.
    """
    if not folder_path or not os.path.isdir(folder_path):
        print("Error: please provide a valid folder path.")
        return 1

    file_hashes = {}
    print(f"Creating baseline hashes for: {folder_path}")

    for root_dir, _, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root_dir, file_name)
            file_hashes[file_path] = calculate_hash(file_path)
            print(f"[HASHED] {file_path}")

    with open(HASH_FILE, "w", encoding="utf-8") as hash_file:
        json.dump(file_hashes, hash_file, indent=4)

    print(f"Baseline hashes saved to {HASH_FILE}.")
    return 0


def check_integrity():
    """Check the integrity of files by comparing current hashes with saved ones.

    Returns:
        int: 0 on success, 1 on error.
    """
    if not os.path.exists(HASH_FILE):
        print(f"Error: baseline hash file '{HASH_FILE}' not found.")
        return 1

    with open(HASH_FILE, "r", encoding="utf-8") as hash_file:
        saved_hashes = json.load(hash_file)

    print("Checking file integrity...")
    removed = 0
    modified = 0
    ok = 0

    for file_path, old_hash in saved_hashes.items():
        current_hash = calculate_hash(file_path)

        if current_hash is None:
            print(f"[REMOVED]  {file_path}")
            removed += 1
        elif current_hash != old_hash:
            print(f"[MODIFIED] {file_path}")
            modified += 1
        else:
            print(f"[OK]       {file_path}")
            ok += 1

    print("\nIntegrity check complete.")
    print(f"OK: {ok}, Modified: {modified}, Removed: {removed}")
    return 0


def main():
    """Main function to parse arguments and execute commands."""
    parser = argparse.ArgumentParser(description="File Integrity Checker ")
    subparsers = parser.add_subparsers(dest="command")

    create_parser = subparsers.add_parser("create", help="Create baseline hashes for a folder")
    create_parser.add_argument("folder", help="Folder path to hash")

    subparsers.add_parser("check", help="Check current files against saved hashes")

    args = parser.parse_args()

    if args.command == "create":
        return save_hashes(args.folder)
    if args.command == "check":
        return check_integrity()

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
