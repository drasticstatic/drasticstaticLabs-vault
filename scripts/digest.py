#!/usr/bin/env python3
"""A home's note and the how/ notes as compact plain text, for a page builder to hand to the box "Ask the session yourself".

    python3 scripts/digest.py <home> [--limit 6000]     the digest, never longer than the limit
    python3 scripts/digest.py <home> --rows             the same facts, one JSON object a line (the shape a database would hold)
    python3 scripts/digest.py --list                    the homes

Nothing is cut in the middle of a line. When everything does not fit, how/ lines go first, then the last facts, and the
digest says that it was shortened. The lines under "Always say" are never dropped.
"""
import json, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vault


def plain(text):
    text = vault.WIKI.sub(lambda m: m.group(2) or m.group(1), text)
    return vault.LINK.sub(lambda m: f"{m.group(1)} ({m.group(2)})", text).replace("**", "").replace("*", "")


def rows(note):
    for heading, bullets in note["sections"]:
        if heading == "Related":
            continue
        for b in bullets:
            cites = [{"url": u, "read": m.group(2)} for m in vault.CITE.finditer(b) for _, u in vault.LINK.findall(m.group(1))]
            yield {"note": note["path"], "kind": note["fields"]["kind"], "section": heading,
                   "text": plain(vault.CITE.sub("", b)).strip(), "sources": cites}


def digest(slug, limit=6000):
    home = vault.load(os.path.join(vault.ROOT, "homes", slug + ".md"))
    always = [r["text"] for r in rows(home) if r["section"] == "Always say"]
    facts = [r for r in rows(home) if r["section"] != "Always say"]
    how = [{"section": "How the homes are kept", "text": f'{n["fields"]["title"]}: {n["fields"]["short"]}',
            "sources": n["fields"]["sources"][:1]} for n in vault.notes("how")]
    total = len(facts) + len(how)

    def build(items):
        urls, out, section = [], [], None
        for r in items:
            if r["section"] != section:
                section = r["section"]
                out.append(f"\n{section}")
            marks = ""
            for s in r["sources"]:
                key = (s["url"], s["read"])
                if key not in urls:
                    urls.append(key)
                marks += f"[{urls.index(key) + 1}]"
            out.append(f'- {r["text"]} {marks}'.rstrip())
        head = [f'{home["fields"]["title"]}: {home["fields"]["short"]}', f'Status: {home["fields"]["status"]}. Read {home["fields"]["updated"]}.',
                "\nAlways say"] + [f"- {a}" for a in always]
        if len(items) < total:
            out.append(f"\nShortened to fit. The whole note: {vault.REPO}/blob/main/homes/{slug}.md")
        return "\n".join(head + out + ["\nSources, each with the day it was read"] + [f"[{i}] {u} ({d})" for i, (u, d) in enumerate(urls, 1)]) + "\n"

    keep = facts + how
    while len(build(keep)) > limit and keep:
        keep.pop()
    text = build(keep)
    if len(text) > limit:
        raise SystemExit(f"digest: the standing lines of {slug} alone are longer than {limit} characters")
    return text


def main(argv):
    if argv == ["--list"]:
        print("\n".join(vault.HOMES)); return
    limit = 6000
    if "--limit" in argv:
        i = argv.index("--limit"); limit = int(argv[i + 1]); del argv[i:i + 2]
    as_rows = "--rows" in argv
    names = [a for a in argv if a != "--rows"]
    if len(names) != 1 or names[0] not in vault.HOMES:
        raise SystemExit(__doc__)
    if as_rows:
        for note in [vault.load(os.path.join(vault.ROOT, "homes", names[0] + ".md"))] + vault.notes("how"):
            for r in rows(note):
                print(json.dumps(r, ensure_ascii=False))
    else:
        sys.stdout.write(digest(names[0], limit))


if __name__ == "__main__":
    main(sys.argv[1:])
