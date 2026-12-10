#!/usr/bin/env python3
"""Fail when client, personal or internal names appear anywhere in the repository.

Usage:
    python3 -I tools/check_terms.py [repo_dir]

Blocked terms are stored only as SHA-256 hashes of their normalized words (tools/blocked-terms.json),
so the list does not publish the names it protects. Two patterns catch identifiers no list can know
in advance: 32-character hex page or document IDs, and email addresses. Output names the file and
line only, never the matched words. Exit 0 when clean, 1 when anything matched.
"""
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATTERNS = [
    ("page-or-document id", re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")),
    ("email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z.]{2,}")),
]
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "dist"}
SKIP_FILES = {"tools/blocked-terms.json"}
# Public links that may carry a blocked word; removed from a line before it is scanned.
ALLOWED_LINKS = ("https://calendly.com/daljeet-saran",)


def _load():
    data = json.loads((HERE / "blocked-terms.json").read_text())
    return data["max_words"], set(data["ngram_sha256"])


MAX_WORDS, BLOCKED = _load()


def words(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z0-9]+", text)


def scan(text):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for link in ALLOWED_LINKS:
            line = line.replace(link, "")
        w = words(line)
        found = False
        for n in range(1, MAX_WORDS + 1):
            for j in range(len(w) - n + 1):
                if hashlib.sha256(" ".join(w[j:j + n]).encode()).hexdigest() in BLOCKED:
                    hits.append((i, "blocked term"))
                    found = True
                    break
            if found:
                break
        for kind, rx in PATTERNS:
            if rx.search(line):
                hits.append((i, kind))
    return hits


def main(root):
    root = Path(root)
    bad = 0
    for p in sorted(root.rglob("*")):
        if not p.is_file() or SKIP_DIRS & set(p.relative_to(root).parts):
            continue
        rel = p.relative_to(root).as_posix()
        if rel in SKIP_FILES:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for line, kind in scan(text):
            print(f"{rel}:{line}: {kind}")
            bad += 1
    print("clean" if not bad else f"{bad} match(es)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
