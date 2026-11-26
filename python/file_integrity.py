
import hashlib
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BASELINE = BASE_DIR / "results" / "baseline.json"
REPORT = BASE_DIR / "results" / "integrity_report.txt"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def record_hash(file_path):
    path = Path(file_path)

    if not path.is_absolute():
        path = BASE_DIR / path

    if not path.is_file():
        print("File not found.")
        return

    file_hash = calculate_hash(path)

    data = {
        "file": str(path.relative_to(BASE_DIR)),
        "sha256": file_hash
    }

    BASELINE.parent.mkdir(parents=True, exist_ok=True)

    with open(BASELINE, "w") as file:
        json.dump(data, file, indent=4)

    print("Original hash recorded successfully.")
    print("SHA-256:", file_hash)


def verify_hash():
    if not BASELINE.exists():
        print("No baseline found. Record a hash first.")
        return

    with open(BASELINE, "r") as file:
        data = json.load(file)

    path = BASE_DIR / data["file"]

    if not path.is_file():
        print("File not found.")
        return

    original_hash = data["sha256"]
    current_hash = calculate_hash(path)

    if current_hash == original_hash:
        status = "INTEGRITY VERIFIED: File is unchanged."
    else:
        status = "WARNING: File has been modified!"

    print(status)

    REPORT.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT, "w") as file:
        file.write("FILE INTEGRITY VERIFICATION REPORT\n")
        file.write("----------------------------------\n")
        file.write(f"File: {data['file']}\n")
        file.write(f"Original Hash: {original_hash}\n")
        file.write(f"Current Hash: {current_hash}\n")
        file.write(f"Status: {status}\n")

    print("Report generated successfully.")


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage:")
        print("python3 python/file_integrity.py record <file>")
        print("python3 python/file_integrity.py verify")
        sys.exit(1)

    if sys.argv[1] == "record" and len(sys.argv) == 3:
        record_hash(sys.argv[2])

    elif sys.argv[1] == "verify" and len(sys.argv) == 2:
        verify_hash()

    else:
        print("Invalid command.")
