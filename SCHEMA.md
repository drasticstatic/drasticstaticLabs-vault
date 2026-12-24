# What a note carries

One rule comes before the rest: **a fact enters only if anyone can open its source without signing in.**

## The front matter

| Field | What it holds |
|---|---|
| `title` | the home's name, as the home writes it |
| `url` | the page a reader should open first |
| `home` | the file's own name for a home, `all` for a note in `how/` |
| `kind` | `home` or `how` |
| `status` | `open` or `being set up` for a home, `in use` for a `how/` note |
| `audience` | always `public` |
| `updated` | the day the note was last read against its sources |
| `short` | the note in one line, used in the index and the digest |
| `people` | optional: names the note uses, all from the home's own public pages |
| `sources` | every address the facts cite, each with `url` and `read`, the day it was read |

## The body

- **A fact is one bullet**, and it ends with where it was read: `([its front page](https://example.org/), read 2026-12-24)`. A blank line stands between facts, so that a reader that cuts notes into passages never cuts a fact in two.
- **`## Always say`** holds the lines that go with every answer about this home: who it speaks for, a risk line, 988. They are the vault's own words, so they carry no source. The digest never drops them.
- **`## Related`** links notes with `[[homes/org]]`, from the top of the vault, so that Obsidian draws the graph.
- Words in “curly quotation marks” are exact.

## What may enter

- A home's public pages: its page on GitHub, its public repositories, its own site, its public changelog. And the public pages about how the homes are kept.
- Never: anything from a private repository, a private page, a message, a call, a members' space or a screen capture. Never an email address, a phone number, a wallet address, a payment handle or a meeting's join link: point to the home's page that has it.
- No advice and no claims about medicine, law or money. A trading note says that trading carries risk of loss.
- PIR's note and Entheo Community's note name no person. A home that is being set up says so, and says that nothing was agreed.
- When a page and a note differ, the page is right. Read it again, correct the note, and change its dates.

## If this becomes a database

The notes stay the source, and the database is built from them. `python3 scripts/digest.py org --rows` already prints one record for each fact, with its section, its text and its sources. The front matter (`title`, `url`) and the short sections also suit the Markdown reader of Alexandrina, the engine behind A.L.E.X. and X.A.N.D.E.R., which takes a folder of Markdown as a library.
