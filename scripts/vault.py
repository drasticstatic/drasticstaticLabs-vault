"""Reads the notes: one small parser shared by check.py, digest.py and index.py. Standard library only.

A note is Markdown with a front matter block in the plain shape SCHEMA.md describes. A fact is one bullet that ends with
its citations: `- The fact. ([label](https://address), read 2026-12-24)`.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/drasticstatic/drasticstaticLabs-vault"

HOMES = ["entheo-community", "the-entheos-project", "find-your-feathers", "the-holy-earth-foundation", "market-athlete", "org",
         "pir", "psanctuary", "psanctuary-church", "rhebekah-star", "taylord-wraps", "tmade-alex", "wilsons-lawn-maintenance",
         "vector-core-holdings", "eric-osborne", "courtney-rose"]
NO_NAMES = {"pir", "entheo-community"}          # no person is named, in the note or in its digest
UNSOURCED = {"Always say", "Related"}           # the vault's own standing lines, and links between notes

CITE = re.compile(r"\(((?:\[[^\]]+\]\(https?://[^)\s]+\)(?:, )?)+), read (\d{4}-\d{2}-\d{2})\)")
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
WIKI = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")


def front(text):
    """(fields, body). Fields are strings; `people` is a list; `sources` is a list of {url, read}."""
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return {}, text
    fields, key = {}, None
    for line in m.group(1).split("\n"):
        item = re.match(r"  - (.*)", line)
        more = re.match(r"    (\w+): (.*)", line)
        top = re.match(r"(\w+):\s*(.*)", line)
        if item and key:
            value = item.group(1)
            pair = re.match(r"(url|read): (.*)", value)
            fields[key].append({pair.group(1): pair.group(2)} if pair else value.strip('"'))
        elif more and key and fields[key] and isinstance(fields[key][-1], dict):
            fields[key][-1][more.group(1)] = more.group(2)
        elif top:
            key = top.group(1)
            value = top.group(2).strip().strip('"')
            fields[key] = value if value else []
        elif line.strip():
            raise ValueError(f"front matter line not understood: {line!r}")
    return fields, m.group(2)


def sections(body):
    """[(heading, [bullets])]; a bullet that wraps over several lines is joined."""
    out = []
    for line in body.split("\n"):
        if line.startswith("## "):
            out.append((line[3:].strip(), []))
        elif out and line.startswith("- "):
            out[-1][1].append(line[2:].strip())
        elif out and out[-1][1] and line.startswith("  ") and line.strip():
            out[-1][1][-1] += " " + line.strip()
    return out


def load(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    fields, body = front(text)
    rel = os.path.relpath(path, ROOT)
    return {"path": rel, "slug": os.path.splitext(os.path.basename(path))[0], "text": text, "fields": fields, "body": body,
            "sections": sections(body)}


def notes(folder, root=None):
    where = os.path.join(root or ROOT, folder)
    return [load(os.path.join(where, n)) for n in sorted(os.listdir(where)) if n.endswith(".md")]
