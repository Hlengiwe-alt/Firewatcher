# Firewatcher — Week 2: Baseline and Change Detection

Firewatcher is a beginner-friendly Python file integrity monitoring project. It uses file hashes to establish a trusted baseline and detect changes during later scans.

## What it detects

- **Added:** a file exists in the current scan but not in the baseline.
- **Modified:** a file exists in both scans, but its hash is different.
- **Deleted:** a file exists in the baseline but not in the current scan.

The project uses SHA-256 by default. It also supports SHA-1 as an optional demonstration. File paths are stored relative to the monitored folder, so the baseline does not depend on the folder's absolute location.

## Project structure

```text
Firewatcher/
├── filewatch.py
├── README.md
├── baseline.json          # created when you run the baseline command
├── test/                  # sample folder being monitored
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   ├── file4.txt
│   └── file5.txt
└── tests/
    └── test_filewatch.py
```

## Requirements

- Python 3.9 or newer
- Pytest is needed only to run the automated tests

Install pytest:

```bash
python -m pip install pytest
```

## 1. Create a baseline

From the project root, run:

```bash
python filewatch.py baseline
```

Firewatcher scans the `test` folder and its subfolders, hashes each file, and saves the path-to-hash dictionary in `baseline.json`.

You can choose another monitored folder:

```bash
python filewatch.py baseline --folder test
```

## 2. Check for changes

Run:

```bash
python filewatch.py check
```

Firewatcher compares the current scan with `baseline.json` and prints separate Added, Modified and Deleted sections.

## 3. Test the change detection manually

After creating the baseline:

1. Add a new file inside `test`, for example `test/new-file.txt`.
2. Edit one of the existing files, for example `test/file1.txt`.
3. Delete another existing file, for example `test/file2.txt`.
4. Run `python filewatch.py check`.
5. Confirm that the three changes appear in their correct sections.

To test subfolders, create a folder such as `test/documents` and add a file inside it. Subfolder files are included in the scan.

To return to a clean demonstration state, restore the sample files and run the baseline command again.

## 4. Run automated tests

From the project root:

```bash
python -m pytest -v
```

The tests use pytest's `tmp_path` fixture, which gives each test its own temporary directory. They cover SHA-256 hashing, recursive folder scanning, saving and loading JSON, detecting added/modified/deleted files, unchanged folders, file edits, and a missing folder.

## How it works

1. `build_snapshot()` walks the monitored folder recursively using `Path.rglob()`.
2. `hash_file()` calculates a SHA-256 digest for each file.
3. `save_baseline()` stores the snapshot as JSON.
4. `load_baseline()` reads the saved snapshot.
5. `compare_snapshots()` uses set operations on dictionary keys to find added and deleted paths, then compares hashes for paths present in both snapshots.

## Scope and limitations

This is a learning project, not a production security product. The baseline JSON file should be protected from unauthorised modification in a real deployment. A person who can change both monitored files and the baseline could hide changes. This version reports file changes when the `check` command is run; it does not continuously monitor the folder in real time.

## Week 2 learning outcomes

- Recursively scanning folders and subfolders
- Using dictionaries and sets to compare file snapshots
- Saving and loading structured data with JSON
- Detecting added, modified and deleted files
- Writing automated tests with temporary folders
