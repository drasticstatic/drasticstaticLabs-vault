#!/usr/bin/env python3
"""Proves that check.py refuses what it should: each case breaks one good note in one way. Nothing is written to disk."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check, vault

CASES = [  # what is broken, the note, the text replaced, its replacement, what the refusal must say
    ("no sources", "homes/org", "sources:", "sauces:", "no sources"),
    ("a fact without a source", "homes/org", "## Taking part\n\n", "## Taking part\n\n- ORG has a secret handshake.\n", "without a source"),
    ("an address that is not listed", "homes/org", "## Taking part\n\n", "## Taking part\n\n- X. ([a](https://example.org/), read 2026-12-24)\n", "not listed"),
    ("not public", "homes/org", "audience: public", "audience: members", "audience"),
    ("an email address", "homes/org", "## Related", "Write to someone" + "@example.org\n\n## Related", "email"),
    ("a phone number", "homes/wilsons-lawn-maintenance", "## Related", "Call (555) 555" + "-0100\n\n## Related", "phone"),
    ("a full name in PIR's note", "homes/pir", "## Related", "Kept by Jane Example.\n\n## Related", "shaped like"),
    ("a first name and initial in Entheo Community's", "homes/entheo-community", "## Related", "Kept by Jane E.\n\n## Related", "shaped like"),
    ("a name other notes use", "homes/pir", "## Related", "Kept by Christopher.\n\n## Related", "names a person"),
    ("no risk line", "homes/market-athlete", "Trading carries risk of loss", "Trading is fun", "must say"),
    ("a pronoun for Erkan", "homes/market-athlete", "Erkan decides what stays", "He decides what stays", "pronoun"),
    ("a private name", "homes/org", "## Related", "Zebedee was here.\n\n## Related", "private list"),
    ("a broken link", "homes/org", "[[how/who-merges]]", "[[how/nowhere]]", "no note"),
]


def main():
    everyone = vault.notes("homes")
    people = {p for n in everyone for p in n["fields"].get("people") or []}
    failed = 0
    for what, name, old, new, expect in CASES:
        note = vault.load(os.path.join(vault.ROOT, name + ".md"))
        assert old in note["text"], f"{what}: the text to break is no longer in {name}"
        assert not check.check_note(note, people, ["Zebedee"]), f"{name} is refused before it is broken"
        note["text"] = note["text"].replace(old, new, 1)
        note["fields"], note["body"] = vault.front(note["text"])
        note["sections"] = vault.sections(note["body"])
        ok = any(expect in b for b in check.check_note(note, people, ["Zebedee"]))
        failed += not ok
        print("ok  " if ok else "FAIL", "refuses", what)
    print(f"selftest: {len(CASES) - failed} of {len(CASES)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
