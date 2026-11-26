
# File Integrity Verification

## Overview
File Integrity Verification is a Python-based
cybersecurity project that detects unauthorized
file modifications using SHA-256 cryptographic hashing.

## Objectives
- Generate SHA-256 hashes.
- Store original file hashes.
- Detect file modifications.
- Verify file integrity.
- Generate integrity reports.

## Technologies Used
- Python 3
- hashlib
- JSON
- pathlib
- Git and GitHub

## Features
1. SHA-256 hash generation.
2. Original hash recording.
3. File modification detection.
4. Integrity verification.
5. Automatic report generation.

## Project Structure
```text
File-Integrity-Verification/
├── python/
├── test-files/
├── results/
├── screenshots/
└── README.md
```

## How to Run

### Record Original Hash
```bash
python3 python/file_integrity.py record test-files/sample.txt
```

### Verify File Integrity
```bash
python3 python/file_integrity.py verify
```

## Working Principle
The application generates a SHA-256 hash
of the selected file and stores it as a baseline.

During verification, a new hash is generated
and compared with the original hash.

If both hashes match, the file is unchanged.
Otherwise, the application reports a modification.

## Conclusion
This project demonstrates the practical use
of cryptographic hashing for file integrity
monitoring and modification detection.
