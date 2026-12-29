"""
Firewatcher - simple file integrity monitoring tool.

Commands:
    python filewatch.py baseline
    python filewatch.py check
    python filewatch.py baseline --folder test --baseline baseline.json
    python filewatch.py check --folder test --baseline baseline.json
"""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Dict


def hash_file(file_path: Path, algorithm: str = "sha256") -> str:
    """Return the hexadecimal hash digest for a file."""
    hasher = hashlib.new(algorithm)
    with file_path.open("rb") as file_handle:
        for chunk in iter(lambda: file_handle.read(4096), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def build_snapshot(folder: Path, algorithm: str = "sha256") -> Dict[str, str]:
    """Create a mapping of relative file paths to their hashes."""
    folder = Path(folder)
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder}")

    snapshot = {}
    for file_path in sorted(folder.rglob("*")):
        if file_path.is_file():
            relative_path = file_path.relative_to(folder).as_posix()
            snapshot[relative_path] = hash_file(file_path, algorithm)
    return snapshot


def save_baseline(snapshot: Dict[str, str], baseline_path: Path) -> None:
    """Save a snapshot as readable JSON."""
    baseline_path = Path(baseline_path)
    baseline_path.parent.mkdir(parents=True, exist_ok=True)
    with baseline_path.open("w", encoding="utf-8") as file_handle:
        json.dump(snapshot, file_handle, indent=4, sort_keys=True)
        file_handle.write("\n")


def load_baseline(baseline_path: Path) -> Dict[str, str]:
    """Load a previously saved JSON baseline."""
    baseline_path = Path(baseline_path)
    with baseline_path.open("r", encoding="utf-8") as file_handle:
        data = json.load(file_handle)
    if not isinstance(data, dict) or not all(
        isinstance(path, str) and isinstance(digest, str)
        for path, digest in data.items()
    ):
        raise ValueError("Baseline must contain a JSON object of path-to-hash strings.")
    return data


def compare_snapshots(baseline: Dict[str, str], current: Dict[str, str]) -> dict:
    """Return added, modified and deleted paths by comparing two snapshots."""
    baseline_paths = set(baseline)
    current_paths = set(current)

    added = sorted(current_paths - baseline_paths)
    deleted = sorted(baseline_paths - current_paths)
    modified = sorted(
        path for path in (baseline_paths & current_paths)
        if baseline[path] != current[path]
    )

    return {"added": added, "modified": modified, "deleted": deleted}


def print_report(changes: dict) -> None:
    """Print each change category in its own section."""
    print("=== File Integrity Report ===")
    for category in ("added", "modified", "deleted"):
        print(f"\n{category.capitalize()} files:")
        paths = changes[category]
        if paths:
            for path in paths:
                print(f"  - {path}")
        else:
            print("  None")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create and check file integrity baselines."
    )
    parser.add_argument(
        "command", choices=("baseline", "check"),
        help="Save a baseline or compare the folder against the saved baseline."
    )
    parser.add_argument(
        "--folder", type=Path, default=Path("test"),
        help="Folder to monitor (default: test)."
    )
    parser.add_argument(
        "--baseline", type=Path, default=Path("baseline.json"),
        help="JSON baseline file (default: baseline.json)."
    )
    parser.add_argument(
        "--algorithm", choices=("sha256", "sha1"), default="sha256",
        help="Hash algorithm (default: sha256)."
    )
    args = parser.parse_args()

    try:
        current_snapshot = build_snapshot(args.folder, args.algorithm)

        if args.command == "baseline":
            save_baseline(current_snapshot, args.baseline)
            print(
                f"Baseline saved to {args.baseline} "
                f"({len(current_snapshot)} files scanned)."
            )
        else:
            if not args.baseline.exists():
                raise FileNotFoundError(
                    f"No baseline found at {args.baseline}. Run the baseline command first."
                )
            baseline = load_baseline(args.baseline)
            changes = compare_snapshots(baseline, current_snapshot)
            print_report(changes)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
