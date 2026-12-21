# FileWatch – File Integrity Monitor (Week 1)

## Project overview
FileWatch is a beginner Python project that calculates a SHA-256 hash for every file in a local `test_folder`. A cryptographic hash acts like a digital fingerprint: if a file's contents change, its hash will normally change too.

The script reads files in binary mode (`rb`) in 4096-byte chunks, so it can process different file types without loading an entire large file into memory. It also reports files that cannot be read instead of stopping the whole run.

## Files in this project
- `filewatch.py` – the Python program.
- `test_folder/` – five small sample text files for safe testing.

## Requirements
- Python 3.8 or later.
- No third-party packages are required.

## How to run using Python IDLE
1. Extract the project folder if you downloaded it as a ZIP.
2. Open Python IDLE.
3. Choose **File → Open**, then open `filewatch.py` from this project folder.
4. In the editor window, choose **Run → Run Module** (or press **F5**).
5. The hashes for the files in `test_folder` will appear in the IDLE Shell.

## How to test whether a change affects a hash
1. Run the program and note the hash shown for `file1.txt`.
2. Open `test_folder/file1.txt` in Notepad.
3. Change one character, save the file, and run `filewatch.py` again.
4. Compare the new hash for `file1.txt` with the original. It should be different.
5. Run the program again without changing any files. The hashes should remain the same.

## Optional: choose the hash algorithm
SHA-256 is used by default. The optional SHA-1 mode is included to demonstrate the difference between algorithms.

From a terminal opened in this project folder, run:
```bash
python filewatch.py --algorithm sha256
python filewatch.py --algorithm sha1
```

SHA-256 is preferred because it has a much stronger security margin. SHA-1 has known collision weaknesses, meaning two different inputs can be made to produce the same hash. SHA-1 should not be used for modern security-sensitive integrity or digital-signature purposes.

## Ethics and legal use
**Only use this tool on files and folders that you own or that you have explicit permission to test. Scanning or attacking systems you do not own or have written permission to test may be illegal. This project is configured to examine only the sample files in its own `test_folder`.**

## Limitations
This Week 1 version calculates and displays hashes. To demonstrate a change, compare the output before and after editing a file. It does not yet keep a saved baseline or automatically alert when files are added, changed, or deleted; those are possible later enhancements.
