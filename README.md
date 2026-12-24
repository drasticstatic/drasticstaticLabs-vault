<!-- readme-standard: 2026-11-02 -->
<div align="center">

<img src="assets/banner.svg" width="100%" alt="drasticstaticLabs-vault: points of light joining into one constellation, for a public shelf of notes about sixteen homes.">

# drasticstaticLabs-vault

*What sixteen homes say about themselves in public, one note each, every fact with its address and the day it was read.*

![Status](https://img.shields.io/badge/Status-first_version-800020?style=flat-square)
![Read](https://img.shields.io/badge/Read-2026--12--24-5c1a2b?style=flat-square)
![For](https://img.shields.io/badge/For-People_and_their_AI_helpers-64748b?style=flat-square)

<img src="assets/icons/map-pin.svg" width="16" height="16" alt=""> **You are here:** drasticstatic › `drasticstaticLabs-vault` · public · `main` is the working branch

</div>

## <img src="assets/icons/compass.svg" width="24" height="24" alt=""> TL;DR

1. <img src="assets/icons/book-open.svg" width="16" height="16" alt=""> **What this is.** A small public knowledge base about the homes on GitHub that Christopher (drasticstatic) looks after, and how they are kept. It repeats only what is already public.
2. <img src="assets/icons/users-round.svg" width="16" height="16" alt=""> **Who it is for.** Anyone with a question about a home, their own AI helper, and the boxes named "Ask the session yourself" on the homes' pages.
3. <img src="assets/icons/footprints.svg" width="16" height="16" alt=""> **Do this first.** Open [INDEX.md](INDEX.md) and pick a home.

Each home speaks for itself, on its own pages. Nothing here speaks for any of them, nothing here is advice, and naming a home does not mean it has endorsed anything. In the US, call or text 988 in a crisis.

## <img src="assets/icons/bot.svg" width="24" height="24" alt=""> Ask your own Claude

Paste this into it, with the home you mean:

> Read https://github.com/drasticstatic/drasticstaticLabs-vault/blob/main/INDEX.md, open the note for the home I name, and answer from that note only. Give the address and the day beside each fact. If the note does not say, tell me so.

## <img src="assets/icons/files.svg" width="24" height="24" alt=""> What is inside

| Path | What it is |
|---|---|
| [`INDEX.md`](INDEX.md) | every note in one line, made by a script |
| [`homes/`](homes) | one note for each home: thirteen open, three being set up |
| [`how/`](how) | how a change travels, who merges, what a helper may do, what may be public |
| [`SCHEMA.md`](SCHEMA.md) | what every note carries, and what may enter |
| [`scripts/`](scripts) | `digest.py` (a home as compact text), `check.py` (refuses a note that breaks the rules), `index.py` |

**Open it in Obsidian:** clone the repository, then *Open folder as vault*. The notes link to each other, so the graph works.

```sh
python3 scripts/digest.py org      # a home, at most 6,000 characters
python3 scripts/check.py           # what the notes are held to
```

## <img src="assets/icons/map-pin.svg" width="24" height="24" alt=""> Each home keeps its own

A home's own vault, a repository named `vault` in its organisation, is the source for that home: its people and their helpers read it there and correct it there. This repository is the index that points to them, and it holds the shared notes in [`how/`](how). Each home's note here names its vault's address; until that vault is open, the address does not answer. Rhebekah Star's home has none yet. Where a home's vault and its note here differ, the home's vault and the public page it cites are right.

## <img src="assets/icons/git-pull-request.svg" width="24" height="24" alt=""> Suggest a change

Is a note about you, or is something wrong or out of date? Open an [issue](../../issues) or a pull request against `main`; a person reads it and merges. If a note is about your home, your word changes it or takes it out. Not on GitHub? Use any way to reach Christopher on the [profile](https://github.com/drasticstatic).

<sub>The front door follows the living [README standard](https://github.com/drasticstatic/my-template/blob/main/README-STANDARD.md). Words in quotation marks belong to the homes that said them. Icons: Phosphor duotone (MIT).</sub>
