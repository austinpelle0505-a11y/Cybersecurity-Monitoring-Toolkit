# CYB 333 Final Project
# Cybersecurity Monitoring Toolkit
# Module 1: File Integrity Monitor
# Author: Augustine Onyango

import hashlib
from datetime import datetime


def calculate_hash(file_path):
    """Calculate the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()


def file_integrity_monitor():
    """Monitor a file for changes using SHA-256."""

    print("\n=== FILE INTEGRITY MONITOR ===")
    print("Timestamp:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    file_path = input("Enter the file name: ").strip()

    try:
        # Calculate the original file hash.
        original_hash = calculate_hash(file_path)

        print("\n[INFO] Baseline hash created.")
        print("Original SHA-256:", original_hash)

        input("\nPress Enter after checking or modifying the file...")

        # Calculate the hash again to detect changes.
        current_hash = calculate_hash(file_path)

        print("\nCurrent SHA-256:", current_hash)
        print("Timestamp:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        # Compare the original and current hashes.
        if original_hash == current_hash:
            print("[PASS] File integrity verified.")
            print("No changes detected.")
        else:
            print("[ALERT] File modification detected!")
            print("The file contents have changed.")

    except FileNotFoundError:
        print("[ERROR] File not found.")

    except PermissionError:
        print("[ERROR] Permission denied.")

    except OSError as error:
        print("[ERROR]", error)


if __name__ == "__main__":
    file_integrity_monitor()
