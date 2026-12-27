#!/usr/bin/env python3
"""
File Integrity Monitor — beginner Blue Team / SOC learning project.

Creates a SHA-256 baseline of a safe test folder, then later checks the
folder against that baseline and reports added, modified and deleted
files. File integrity monitoring is a core defensive-security control:
unexpected changes to important files can be an early sign of tampering.

Use only on folders you own. Educational tool, not production-grade FIM.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def sha256_of(path):
    """Return the SHA-256 hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scan(directory):
    """Map relative path -> sha256 for every file under directory."""
    base = Path(directory)
    return {
        str(path.relative_to(base)): sha256_of(path)
        for path in sorted(base.rglob("*"))
        if path.is_file()
    }


def cmd_init(args):
    hashes = scan(args.dir)
    Path(args.baseline).write_text(json.dumps(hashes, indent=2), encoding="utf-8")
    print(f"Baseline created: {args.baseline} ({len(hashes)} file(s) hashed)")
    for name, digest in hashes.items():
        print(f"  {digest[:16]}...  {name}")
    return 0


def cmd_check(args):
    if not Path(args.baseline).exists():
        print(f"Error: baseline not found: {args.baseline}. Run init first.", file=sys.stderr)
        return 2
    baseline = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
    current = scan(args.dir)

    added = sorted(set(current) - set(baseline))
    deleted = sorted(set(baseline) - set(current))
    modified = sorted(
        name for name in set(baseline) & set(current)
        if baseline[name] != current[name]
    )

    print("=" * 62)
    print("FILE INTEGRITY CHECK (SHA-256, safe test folder)")
    print("=" * 62)
    print(f"Files in baseline : {len(baseline)}")
    print(f"Files now         : {len(current)}")
    print(f"Added             : {len(added)}")
    for name in added:
        print(f"  [+] ADDED    {name}")
    print(f"Modified          : {len(modified)}")
    for name in modified:
        print(f"  [!] MODIFIED {name}")
        print(f"      baseline {baseline[name][:16]}... -> current {current[name][:16]}...")
    print(f"Deleted           : {len(deleted)}")
    for name in deleted:
        print(f"  [-] DELETED  {name}")

    if added or modified or deleted:
        print("\nResult: CHANGES DETECTED - investigate before trusting these files.")
        return 1
    print("\nResult: OK - all files match the baseline.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="SHA-256 file integrity monitor for a safe test folder.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, help_text in [("init", "Create a baseline"), ("check", "Check against the baseline")]:
        p = sub.add_parser(name, help=help_text)
        p.add_argument("--dir", default="test_data", help="Folder to monitor (default: test_data)")
        p.add_argument("--baseline", default="baseline.json", help="Baseline file (default: baseline.json)")
    args = parser.parse_args(argv)
    if not Path(args.dir).is_dir():
        print(f"Error: folder not found: {args.dir}", file=sys.stderr)
        return 2
    return cmd_init(args) if args.command == "init" else cmd_check(args)


if __name__ == "__main__":
    raise SystemExit(main())
