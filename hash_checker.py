import hashlib
import os


def calculate_file_hashes(file_path):
    """Calculates SHA-256 and MD5 hashes of a file in chunks."""
    sha256_hash = hashlib.sha256()
    md5_hash = hashlib.md5()

    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256_hash.update(chunk)
            md5_hash.update(chunk)

    return sha256_hash.hexdigest(), md5_hash.hexdigest()


def calculate_text_hashes(text):
    """Calculates SHA-256 and MD5 hashes of a text string."""
    encoded = text.encode("utf-8")
    return hashlib.sha256(encoded).hexdigest(), hashlib.md5(encoded).hexdigest()


def main():
    print("=== File Integrity & Hash Checker ===")
    print("1. Generate File Hash (SHA-256 & MD5)")
    print("2. Verify File Integrity Against Known SHA-256 Hash")
    print("3. Generate Text/String Hash")

    choice = input("\nSelect an option (1/2/3): ").strip()

    if choice in ("1", "2"):
        file_path = input("Enter the file path: ").strip()
        if not os.path.isfile(file_path):
            print(f"Error: File '{file_path}' does not exist.")
            return

        sha256_val, md5_val = calculate_file_hashes(file_path)
        print(f"\nFile:    {file_path}")
        print(f"SHA-256: {sha256_val}")
        print(f"MD5:     {md5_val}")

        if choice == "2":
            expected_hash = input("\nPaste expected SHA-256 hash: ").strip().lower()
            if sha256_val == expected_hash:
                print("\n[VERIFIED] Hashes match! File integrity is intact.")
            else:
                print("\n[ALERT] Hash mismatch! File may have been modified or corrupted.")

    elif choice == "3":
        text = input("Enter text to hash: ")
        if not text:
            print("Error: Text cannot be empty.")
            return
        sha256_val, md5_val = calculate_text_hashes(text)
        print(f"\nSHA-256: {sha256_val}")
        print(f"MD5:     {md5_val}")

    else:
        print("Error: Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
