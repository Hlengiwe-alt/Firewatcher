import json
from pathlib import Path

import pytest

from filewatch import (
    build_snapshot,
    compare_snapshots,
    hash_file,
    load_baseline,
    save_baseline,
)


def test_hash_file_returns_sha256_digest(tmp_path):
    file_path = tmp_path / "hello.txt"
    file_path.write_text("hello", encoding="utf-8")

    assert hash_file(file_path) == (
        "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    )


def test_snapshot_includes_files_in_subfolders(tmp_path):
    (tmp_path / "root.txt").write_text("root", encoding="utf-8")
    nested = tmp_path / "docs"
    nested.mkdir()
    (nested / "note.txt").write_text("nested", encoding="utf-8")

    snapshot = build_snapshot(tmp_path)

    assert set(snapshot) == {"root.txt", "docs/note.txt"}


def test_save_and_load_baseline(tmp_path):
    baseline_path = tmp_path / "baseline.json"
    snapshot = {"a.txt": "abc123", "folder/b.txt": "def456"}

    save_baseline(snapshot, baseline_path)

    assert load_baseline(baseline_path) == snapshot
    assert json.loads(baseline_path.read_text(encoding="utf-8")) == snapshot


def test_compare_detects_added_modified_and_deleted_files():
    baseline = {
        "same.txt": "same-hash",
        "changed.txt": "old-hash",
        "removed.txt": "removed-hash",
    }
    current = {
        "same.txt": "same-hash",
        "changed.txt": "new-hash",
        "new.txt": "new-file-hash",
    }

    changes = compare_snapshots(baseline, current)

    assert changes == {
        "added": ["new.txt"],
        "modified": ["changed.txt"],
        "deleted": ["removed.txt"],
    }


def test_unchanged_snapshot_reports_no_changes():
    snapshot = {"one.txt": "hash-one", "sub/two.txt": "hash-two"}

    assert compare_snapshots(snapshot, snapshot) == {
        "added": [],
        "modified": [],
        "deleted": [],
    }


def test_editing_a_file_is_detected_as_modified(tmp_path):
    file_path = tmp_path / "edit-me.txt"
    file_path.write_text("before", encoding="utf-8")
    baseline = build_snapshot(tmp_path)

    file_path.write_text("after", encoding="utf-8")
    current = build_snapshot(tmp_path)

    assert compare_snapshots(baseline, current)["modified"] == ["edit-me.txt"]


def test_missing_folder_raises_error(tmp_path):
    missing_folder = tmp_path / "does-not-exist"

    with pytest.raises(FileNotFoundError):
        build_snapshot(missing_folder)
