#!/usr/bin/env python3
"""Build the ChatGPT versions of the skills from skills/.

Usage:
    python3 -I tools/build_chatgpt.py [repo_dir] [--check]

Writes, from skills/*/SKILL.md (and each skill's references/*.md) only:
    chatgpt/skills/<skill>.md         one skill, method and references, to attach as a file to a
                                      custom GPT or ChatGPT Project (or paste, if it fits)
    chatgpt/motif-skills-all.md       every skill in one file, to attach as knowledge
    chatgpt/project-instructions.md   short instructions that route each request to one skill

The method text is carried word for word. Scripts stay in this repository; each file says where.
With --check, builds into a temporary folder and exits 1 if chatgpt/ differs (CI uses this).
Standard library only.
"""
import argparse
import filecmp
import shutil
import sys
import tempfile
from pathlib import Path

REPO_URL = "https://github.com/motifplatforms/motif-skills"
PASTE_LIMIT = 8000  # a custom GPT's Instructions box


def frontmatter(text):
    if not text.startswith("---\n"):
        raise ValueError("no frontmatter")
    end = text.find("\n---\n", 4)
    fm = {}
    for line in text[4:end].splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1].replace('\\"', '"')
        fm[k.strip()] = v
    return fm, text[end + 5:].lstrip("\n")


def skill_doc(d):
    fm, body = frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
    parts = [f"# Skill: {fm['name']}", "", f"**Use when:** {fm['description']}", ""]
    scripts = sorted(p.name for p in (d / "scripts").glob("*.py")) if (d / "scripts").is_dir() else []
    if scripts:
        parts += [f"**Scripts:** {', '.join(scripts)} live in {REPO_URL}/tree/main/skills/{d.name}/scripts. "
                  "Run them in ChatGPT's code tool after uploading them, or locally.", ""]
    parts += [body.rstrip(), ""]
    refs = sorted((d / "references").glob("*.md")) if (d / "references").is_dir() else []
    for r in refs:
        parts += [f"## Reference: {r.name}", "", r.read_text(encoding="utf-8").rstrip(), ""]
    return fm, "\n".join(parts)


def build(repo, out):
    skills = sorted(p for p in (repo / "skills").iterdir() if (p / "SKILL.md").is_file())
    if out.exists():
        shutil.rmtree(out)
    (out / "skills").mkdir(parents=True)
    rows, every = [], []
    for d in skills:
        fm, doc = skill_doc(d)
        (out / "skills" / f"{d.name}.md").write_text(doc, encoding="utf-8")
        every.append(doc)
        fits = "paste or attach" if len(doc) <= PASTE_LIMIT else "attach as a file"
        rows.append(f"| {d.name} | {fm['description'].split('. ')[0].rstrip('.')} | {fits} |")
    (out / "motif-skills-all.md").write_text("\n\n---\n\n".join(every), encoding="utf-8")
    router = [
        "# Motif skills: project instructions",
        "",
        "Paste this into a custom GPT's or Project's instructions and attach motif-skills-all.md as a file.",
        "",
        "For each request, pick the ONE skill below whose 'Use when' fits best, say which one in a short",
        "first line, then follow that skill's method from the attached file exactly. If two fit, use the",
        "router skill motif-methods to choose. If none fits, answer normally and say no skill applied.",
        "",
        "| Skill | Use when | In ChatGPT |",
        "|---|---|---|",
        *rows,
        "",
        f"Source and scripts: {REPO_URL}",
        "",
    ]
    (out / "project-instructions.md").write_text("\n".join(router), encoding="utf-8")


def same(a, b):
    c = filecmp.dircmp(a, b)
    if c.left_only or c.right_only or c.diff_files or c.funny_files:
        return False
    return all(same(a / s, b / s) for s in c.common_dirs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=".")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    if a.check:
        with tempfile.TemporaryDirectory() as t:
            build(repo, Path(t) / "chatgpt")
            ok = (repo / "chatgpt").is_dir() and same(Path(t) / "chatgpt", repo / "chatgpt")
        print("chatgpt/ matches skills/" if ok else "chatgpt/ is out of date: run tools/build_chatgpt.py")
        return 0 if ok else 1
    build(repo, repo / "chatgpt")
    print(f"built chatgpt/ from {len(list((repo / 'skills').iterdir()))} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
