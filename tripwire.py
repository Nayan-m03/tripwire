"""
PSEUDOCODE:
===========
PROGRAM tripwire

  FUNCTION hash_file(filepath):
    Open file in binary read mode
    Read all bytes
    Compute MD5 hash of bytes
    Return hex digest string

  FUNCTION create_record(directory, record_file):
    Validate that directory exists
    Get list of all files in directory (excluding the record file itself)
    Open record_file for writing
    Write directory path as first line
    FOR each file in directory:
      Compute hash of file
      Write "filename hash" as a line in record_file
    Print success message

  FUNCTION evaluate_directory(record_file):
    Validate that record_file exists
    Read record_file — first line is directory path, rest are filename-hash pairs
    Get current list of files in directory
    Initialize lists: modified=[], added=[], removed=[]
    FOR each current file in directory:
      IF file exists in record: compare hashes → if different, add to modified
      ELSE: add to added
    FOR each recorded file not seen in current directory: add to removed
    Print directory path
    Print Modified, Removed, Added lists

  MAIN:
    IF 4 arguments AND args[3] == "c": CALL create_record
    ELSE IF 2 arguments: CALL evaluate_directory
    ELSE: print usage error and exit
"""

import sys
import os
import hashlib


def hash_file(filepath):
    # Open the file in binary mode and compute its MD5 checksum
    try:
        with open(filepath, "rb") as f:
            data = f.read()
        file_hash = hashlib.md5(data).hexdigest()
        return file_hash
    except IOError as e:
        print(f"Error reading file '{filepath}': {e}")
        sys.exit(1)


def create_record(directory, record_file):
    # Validate the directory exists
    if not os.path.isdir(directory):
        print(f"Error: '{directory}' is not a valid directory.")
        sys.exit(1)

    abs_directory = os.path.abspath(directory)
    record_path = os.path.join(abs_directory, record_file)

    # Get all files in the directory, skip the record file itself
    try:
        all_files = [
            f for f in os.listdir(abs_directory)
            if os.path.isfile(os.path.join(abs_directory, f)) and f != record_file
        ]
    except OSError as e:
        print(f"Error listing directory '{abs_directory}': {e}")
        sys.exit(1)

    # Write the record file
    try:
        with open(record_path, "w") as record:
            record.write(abs_directory + "\n")
            for filename in sorted(all_files):
                filepath = os.path.join(abs_directory, filename)
                file_hash = hash_file(filepath)
                record.write(f"{filename} {file_hash}\n")

        print(f"Record created successfully: {record_path}")
        print(f"Recorded {len(all_files)} file(s) from '{abs_directory}'.")

    except IOError as e:
        print(f"Error writing record file '{record_path}': {e}")
        sys.exit(1)


def evaluate_directory(record_file):
    # Validate the record file exists
    if not os.path.isfile(record_file):
        print(f"Error: Record file '{record_file}' not found.")
        sys.exit(1)

    # Read all lines from the record file
    try:
        with open(record_file, "r") as f:
            lines = f.read().splitlines()
    except IOError as e:
        print(f"Error reading record file '{record_file}': {e}")
        sys.exit(1)

    if not lines:
        print("Error: Record file is empty.")
        sys.exit(1)

    # First line is the directory path
    directory = lines[0].strip()

    if not os.path.isdir(directory):
        print(f"Error: Directory '{directory}' from record does not exist.")
        sys.exit(1)

    # Build dictionary of recorded filename -> hash
    recorded = {}
    for line in lines[1:]:
        line = line.strip()
        if line:
            parts = line.split()
            if len(parts) == 2:
                recorded[parts[0]] = parts[1]
            else:
                print(f"Warning: Skipping malformed record line: '{line}'")

    # Get current files in directory, skip the record file
    record_basename = os.path.basename(record_file)
    try:
        current_files = [
            f for f in os.listdir(directory)
            if os.path.isfile(os.path.join(directory, f)) and f != record_basename
        ]
    except OSError as e:
        print(f"Error listing directory '{directory}': {e}")
        sys.exit(1)

    # Compare current files against the record
    modified = []
    added = []
    seen = set()

    for filename in current_files:
        if filename in recorded:
            seen.add(filename)
            current_hash = hash_file(os.path.join(directory, filename))
            if current_hash != recorded[filename]:
                modified.append(filename)
        else:
            added.append(filename)

    # Files in record but not seen in directory were removed
    removed = [f for f in recorded if f not in seen]

    # Print the report
    print(directory)
    print()
    print("Modified:")
    if modified:
        for f in sorted(modified):
            print(f"  {f}")
    else:
        print("  (none)")

    print()
    print("Removed:")
    if removed:
        for f in sorted(removed):
            print(f"  {f}")
    else:
        print("  (none)")

    print()
    print("Added:")
    if added:
        for f in sorted(added):
            print(f"  {f}")
    else:
        print("  (none)")


def main():
    args = sys.argv

    if len(args) == 4:
        if args[3].lower() == "c":
            create_record(args[1], args[2])
        else:
            print("Error: Fourth argument must be 'c' to create a record.")
            print("Usage: python3 tripwire.py <directory> <recordFile> c")
            sys.exit(1)

    elif len(args) == 2:
        evaluate_directory(args[1])

    else:
        print("Error: Invalid number of arguments.")
        print()
        print("Usage:")
        print("  Create record : python3 tripwire.py <directory> <recordFile> c")
        print("  Evaluate      : python3 tripwire.py <recordFile>")
        sys.exit(1)


if __name__ == "__main__":
    main()
