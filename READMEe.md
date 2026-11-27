# File Integrity & Hash Checker

A Python cryptographic utility developed as part of the **VirtualWorks Cyber Security Internship** (`task5`). This tool generates SHA-256 and MD5 checksums for files and strings, allowing users to verify file integrity and detect unauthorized tampering or download corruption.

## Features
- **Cryptographic Hashing:** Computes both SHA-256 and MD5 digests using chunked file reading to handle files of any size efficiently.
- **Integrity Verification:** Compares a file's computed SHA-256 hash against an expected checksum to confirm authenticity.
- **String Hashing Mode:** Quickly generates cryptographic hashes for plain text inputs.
- **Zero External Dependencies:** Built entirely with Python's standard `hashlib` and `os` modules.

## Prerequisites
- Python 3.x

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/virtualworks-file-integrity-checker.git
   cd virtualworks-file-integrity-checker
