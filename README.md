<div align="center">

![File Integrity Monitor](banner.svg)

# File Integrity Monitor

### SHA-256 baselines and change detection

**Beginner-friendly Blue Team / SOC learning project — educational, not production-grade.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-0f766e?style=flat-square)](LICENSE)

</div>

![Actual execution output](screenshot.png)

*Screenshot: real terminal output from running this project on its fictional sample data.*

---

## Overview

A beginner file integrity monitoring (FIM) tool. It hashes every file in a safe test folder with SHA-256 to create a baseline, then re-checks the folder later and reports added, modified and deleted files. Unexpected file changes are a classic early warning sign that defenders watch for.

## Objectives

- Understand hashing and why SHA-256 detects even tiny file changes
- Practise baseline-and-compare monitoring, a core Blue Team control
- Build a small CLI with subcommands using `argparse`

## Features

- SHA-256 hashing of every file in a folder (read in chunks)
- `init` command to create a JSON baseline
- `check` command reporting added / modified / deleted files
- Shows old vs new hash prefixes for modified files
- Exit code 1 when changes are detected, 0 when clean
- Ships with a safe fictional `test_data/` folder

## Requirements

- Python 3.10 or newer
- No third-party packages — standard library only (see `requirements.txt`)

## Installation

```bash
git clone https://github.com/hasnaincyber/file-integrity-monitor.git
cd file-integrity-monitor
```

No installation step is needed beyond Python itself.

## Usage

```bash
# 1. Create the baseline
python3 file_integrity.py init --dir test_data --baseline baseline.json

# 2. Check later (try editing a file in test_data first)
python3 file_integrity.py check --dir test_data --baseline baseline.json
```

`baseline.json` is generated locally and is git-ignored — create your own with `init`.

## Sample Output Summary

After `init`, a clean `check` reports all 3 sample files matching the baseline. Editing `test_data/notes.txt` and re-running `check` reports that file as MODIFIED with its old and new hash prefixes and a CHANGES DETECTED result — see the screenshot, captured during exactly that test.

## Folder Structure

```
file-integrity-monitor/
├── file_integrity.py
├── test_data/          # safe fictional sample files
│   ├── config.txt
│   ├── notes.txt
│   └── users.txt
├── banner.svg
├── screenshot.png
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```


## What I Learned

How hashing works, why baselines must be stored safely, and how file integrity monitoring fits into SOC detection.

## Limitations

- Educational beginner project — **not** a production-grade security tool.
- Uses **fictional/sample data only**. Do not use it as your only defence or monitoring method.
- Simple rule-based logic can produce false positives and false negatives; a real SOC would correlate multiple sources, tune thresholds, and investigate context before acting.

## Author

**Syed Muhammad Hasnain Raza Taqvi** — BS Cyber Security student, Dawood University of Engineering & Technology, Karachi. Focus: Blue Team & SOC Analysis.

- GitHub: [@hasnaincyber](https://github.com/hasnaincyber)
- LinkedIn: [Syed Muhammad Hasnain Raza Taqvi](https://www.linkedin.com/in/syed-m-hasnain-raza-taqvi-86186a368)

## Licence

MIT — see [LICENSE](LICENSE).
