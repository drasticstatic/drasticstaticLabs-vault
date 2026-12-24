#!/usr/bin/env python3
"""Refuses a note that breaks SCHEMA.md. Exit 0: every note may stand. Exit 1: each reason is named, with its file.

    python3 scripts/check.py            the notes, their digests, INDEX.md, and the public-lane scanner over the whole tree
    python3 scripts/check.py --live     also opens every address without signing in, and names any that does not answer

A list of names that must not appear is itself a list of names, so none is kept here. Three things stand in for it: in the
two homes that name nobody, anything shaped like a person's name is refused; so is anyone another note names in `people`;
and VAULT_PRIVATE_NAMES may point at a file outside this repository, one name a line, which no note may contain.
What is matched from that file is never printed.
"""
import datetime, os, re, shutil, subprocess, sys, tempfile, urllib.error, urllib.request
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import digest, index, vault

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]*\w")
PHONE = re.compile(r"(?<![\w/])(?:\+?\d{1,3}[ .-]?)?(?:\(\d{3}\)|\d{3})[ .-]?\d{3}[ .-]?\d{4}(?!\w)")
URL = re.compile(r"https?://[^\s)>\]]+")
PAIR = re.compile(r"\b[A-Z][a-z]+ [A-Z](?:[a-z]+\b|\.?(?![\w.]))")   # First Last, or First L; not "Ask L.E.X.I."
# Capitalised pairs that are not people, for the homes that name nobody.
NOT_PEOPLE = {"Entheo Community", "Its Weekly", "Psychedelics In"}
PRONOUN = re.compile(r"\b(?:he|him|his|himself|she|her|hers|herself)\b", re.I)
NO_PRONOUN = {"market-athlete", "find-your-feathers", "rhebekah-star", "vector-core-holdings", "eric-osborne", "courtney-rose"}
RISK = "Trading carries risk of loss"
MUST = {"market-athlete": [RISK], "tmade-alex": [RISK], "entheo-community": ["set up by a member"],
        "the-entheos-project": ["In the US, call or text 988", "Nothing here speaks for The Entheos Project"],
        "eric-osborne": ["before Eric Osborne was asked", "has not agreed to anything"],
        "courtney-rose": ["before Courtney Rose was asked", "has not agreed to anything"],
        "rhebekah-star": ["Nothing here speaks for Rhebe"], "find-your-feathers": ["Nothing here speaks for Heather"]}
NEVER = {"courtney-rose": r"McClure", "eric-osborne": r"McClure", "org": r"O-R-G"}
CLAIM = re.compile(r"\b(?:partnered|endorsed by|officially approved|guaranteed|cures?|heals?|risk-free|tax-deductible)\b", re.I)


def check_note(n, people, private):
    bad, f, slug = [], n["fields"], n["slug"]
    say = bad.append
    for key in ("title", "url", "home", "kind", "status", "audience", "updated", "short", "sources"):
        if not f.get(key):
            say(f"front matter has no {key}")
    kind = "home" if n["path"].startswith("homes") else "how"
    if f.get("kind") != kind: say(f"kind must be {kind}")
    if f.get("audience") != "public": say("audience must be public")
    if kind == "home" and (slug not in vault.HOMES or f.get("home") != slug): say("home must be the file's name, and one of the sixteen")
    if kind == "how" and f.get("home") != "all": say("home must be all")
    if f.get("status") not in ("open", "being set up", "in use"): say("status must be open, being set up or in use")
    today = datetime.date.today().isoformat()
    listed = {}
    for s in f.get("sources") or []:
        if not isinstance(s, dict) or not s.get("url", "").startswith("https://") or not re.fullmatch(r"\d{4}-\d\d-\d\d", s.get("read", "")):
            say("a source needs an https address and the day it was read"); continue
        if s["read"] > today: say(f'read in the future: {s["url"]}')
        listed[s["url"]] = s["read"]
    cited = set()
    for heading, bullets in n["sections"]:
        if heading in vault.UNSOURCED: continue
        if not bullets: say(f'"{heading}" has no facts')
        for b in bullets:
            cites = list(vault.CITE.finditer(b))
            if not cites: say(f"a fact without a source: {b[:70]}"); continue
            for m in cites:
                for _, u in vault.LINK.findall(m.group(1)):
                    cited.add(u)
                    if listed.get(u) != m.group(2): say(f"cited, but not listed with that day: {u}")
    for u in listed:
        if u not in cited: say(f"listed, but no fact cites it: {u}")
    if kind == "home" and "Always say" not in [h for h, _ in n["sections"]]: say('no "Always say" section')

    prose = URL.sub(" ", n["text"])
    if EMAIL.search(prose): say("an email address")
    if PHONE.search(prose): say("a phone number")
    if CLAIM.search(prose): say(f"a claim no note makes: {CLAIM.search(prose).group(0)}")
    for need in MUST.get(slug, []):
        if need not in n["body"]: say(f'must say: "{need}"')
    if slug in NEVER and re.search(NEVER[slug], prose): say("a form of the name this home does not use")
    if slug in NO_PRONOUN and PRONOUN.search(prose): say(f'a pronoun nobody stated: "{PRONOUN.search(prose).group(0)}"')
    if slug in vault.NO_NAMES or kind == "how": bad += names_in(prose, people)
    if any(p.lower() in n["text"].lower() for p in private): say("a name from the private list")
    for target, _ in vault.WIKI.findall(n["body"]):
        if not os.path.isfile(os.path.join(vault.ROOT, target.strip() + ".md")): say(f"a link to no note: [[{target}]]")
    return [f'{n["path"]}: {b}' for b in bad]


def names_in(prose, people):
    out = [f'names a person: "{p}"' for p in sorted(people) if re.search(rf"\b{re.escape(p)}\b", prose)]
    return out + [f'shaped like a person\'s name: "{m}"' for m in sorted(set(PAIR.findall(prose))) if m not in NOT_PEOPLE]


def scan():
    """The fleet's public-lane tripwire over what a visitor would get. It refuses agents' rule files by name, so those stay out."""
    with tempfile.TemporaryDirectory() as d:
        for name in ("README.md", "SCHEMA.md", "INDEX.md", "homes", "how", "assets"):
            src, dst = os.path.join(vault.ROOT, name), os.path.join(d, name)
            if os.path.isdir(src): shutil.copytree(src, dst)
            elif os.path.isfile(src): shutil.copy(src, dst)
        return subprocess.run(["sh", os.path.join(vault.ROOT, "scripts", "scan-public-lane.sh"), d], capture_output=True, text=True)


def live(urls):
    bad = []
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30): pass
        except urllib.error.HTTPError as e:
            bad.append(f"{e.code} {u}")
        except Exception as e:
            bad.append(f"{type(e).__name__} {u}")
    return bad


def main(argv):
    homes, how = vault.notes("homes"), vault.notes("how")
    people = {p for n in homes for p in n["fields"].get("people") or []}
    private, path = [], os.environ.get("VAULT_PRIVATE_NAMES")
    if path:
        with open(path, encoding="utf-8") as f: private = [x.strip() for x in f if x.strip()]
    bad = [b for n in homes + how for b in check_note(n, people, private)]
    bad += [f"homes/{s}.md: missing" for s in vault.HOMES if s not in {n["slug"] for n in homes}]
    longest = 0
    if not bad:
        for s in vault.HOMES:
            text = digest.digest(s); longest = max(longest, len(text))
            if s in vault.NO_NAMES: bad += [f"digest of {s}: {x}" for x in names_in(URL.sub(" ", text), people)]
        with open(os.path.join(vault.ROOT, "INDEX.md"), encoding="utf-8") as f:
            if f.read() != index.render(): bad.append("INDEX.md: out of date; run python3 scripts/index.py")
    r = scan()
    if r.returncode: bad.append("the public-lane scanner refused:\n" + (r.stdout + r.stderr).strip())
    urls = sorted({u.rstrip(".,") for n in homes + how for u in URL.findall(n["text"])})
    if "--live" in argv:
        dead = live(urls)
        print(f"live: {len(urls) - len(dead)} of {len(urls)} addresses open without signing in")
        for d in dead: print("  did not open:", d)
    if bad:
        print("\n".join(bad)); print(f"check: REFUSED, {len(bad)} reason(s)"); return 1
    print(f"check: {len(homes)} homes and {len(how)} how notes may stand; {len(urls)} addresses; longest digest {longest} characters;"
          f" private name list {'used' if path else 'not given'}")
    print("scanner:", ((r.stdout + r.stderr).strip().splitlines() or ["clean"])[-1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
