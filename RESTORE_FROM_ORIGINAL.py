#!/usr/bin/env python3
"""Restore original QUESTRO extension files from the trusted v2.9.3 source archive.

This utility overwrites expected application files only. It never deletes files,
never removes SECURITY.md or integrity.json, and refuses an untrusted backup.
Run from the extracted package root:
  python RESTORE_FROM_ORIGINAL.py /path/to/QUESTRO-v2_9_3-source.zip
"""
from pathlib import Path
import hashlib, sys, zipfile

EXPECTED_BACKUP_SHA256 = "22000efe02aa94c025f6cd5fd3b0bde6d500dcd1e75f15d4e0a6d0cf6bfe323d"
ROOT = Path(__file__).resolve().parent
PROTECTED_FILES = {"ext/SECURITY.md", "ext/integrity.json"}

def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if len(sys.argv) != 2:
        print("Usage: python RESTORE_FROM_ORIGINAL.py /path/to/QUESTRO-v2_9_3-source.zip")
        return 2
    backup = Path(sys.argv[1]).expanduser().resolve()
    if not backup.is_file():
        print("ERROR: trusted original ZIP not found; no files changed.")
        return 2
    if sha256_file(backup) != EXPECTED_BACKUP_SHA256:
        print("ERROR: backup fingerprint does not match the trusted original; no files changed.")
        return 2
    restored = []
    with zipfile.ZipFile(backup, "r") as z:
        for info in z.infolist():
            name = info.filename
            if not name.startswith("ext/") or info.is_dir():
                continue
            if name in PROTECTED_FILES:
                continue
            rel = Path(name)
            if rel.is_absolute() or ".." in rel.parts:
                raise ValueError(f"Unsafe path in backup: {name}")
            target = ROOT / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(info))
            restored.append(name)
    print(f"Restored {len(restored)} original application files.")
    print("Protection files were preserved. No files were deleted.")
    verifier = ROOT / "VERIFY_INTEGRITY.py"
    if verifier.is_file():
        import subprocess
        result = subprocess.run([sys.executable, str(verifier)], cwd=ROOT)
        return result.returncode
    print("WARNING: VERIFY_INTEGRITY.py is missing; run a fresh trusted package instead.")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
