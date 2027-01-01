#!/usr/bin/env python3
"""Verify QUESTRO files against ext/integrity.json. Run from extracted archive root."""
from pathlib import Path
import hashlib, json, sys

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "ext" / "integrity.json"

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        if data.get("algorithm") != "SHA-256" or not isinstance(data.get("files"), list):
            raise ValueError("Unsupported or invalid integrity manifest")
        expected = {}
        for item in data["files"]:
            rel = item["path"]
            p_rel = Path(rel)
            if p_rel.is_absolute() or ".." in p_rel.parts:
                raise ValueError(f"Unsafe manifest path: {rel}")
            expected[rel] = item
        actual = set()
        ext = ROOT / "ext"
        for p in ext.rglob("*"):
            if p.is_file() and p != MANIFEST:
                actual.add(p.relative_to(ROOT).as_posix())
        missing = sorted(set(expected) - actual)
        unexpected = sorted(actual - set(expected))
        changed = []
        for rel, item in expected.items():
            p = ROOT / rel
            if not p.is_file():
                continue
            if p.stat().st_size != item.get("size") or sha256(p) != item.get("sha256"):
                changed.append(rel)
        if missing or unexpected or changed:
            print("INTEGRITY CHECK FAILED")
            for label, paths in (("Missing", missing), ("Unexpected", unexpected), ("Changed", changed)):
                for rel in paths:
                    print(f"  {label}: {rel}")
            return 1
        print(f"INTEGRITY OK — {len(expected)} files verified (SHA-256).")
        print("This confirms consistency with this manifest; it does not authenticate the publisher.")
        return 0
    except Exception as exc:
        print(f"INTEGRITY CHECK ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
