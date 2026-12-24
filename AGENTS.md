# AGENTS.md: rules for a helper working here

This repository is public. Write only what anyone may read.

1. **Read [`SCHEMA.md`](SCHEMA.md) first.** A fact needs a public address and the day you read it. Open the page; do not write from memory or from another note.
2. **Never bring in** anything from a private repository, a private page, a message, a call, a members' space or a screen capture, not even to "correct" a note.
3. **Words.** ORG is written "ORG". Erkan, Heather, Rhebe, Eric Osborne and Courtney Rose are named without a pronoun. PIR's note, Entheo Community's note and everything in `how/` name no person. The Entheos Project's note uses only its founder's own published pages. Eric Osborne and Courtney Rose have not agreed to anything, and their notes say so.
4. **After any change:** `python3 scripts/index.py`, then `python3 scripts/check.py`, then `python3 scripts/check.selftest.py`. Add `--live` to `check.py` when you changed an address. A refusal is fixed in the note, never by loosening the check to pass.
5. **Commit** on a short branch with the two credit lines ([the spec](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md)); run `sh scripts/install-hooks.sh` once in a fresh clone. Open a pull request into `main` and stop: a person merges, with a merge commit.
6. **Delete nothing.** Move it with `git mv`, or mark it retired.
7. **Before each commit,** `git ls-files -o -i --exclude-standard` shows any file the long `.gitignore` swallowed (folders named `lib`, `site`, `build`, `keys` and others, files starting `seed`, any `.json`).
