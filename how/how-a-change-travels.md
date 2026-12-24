---
title: "How a change travels"
url: https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-001-how-a-change-travels.md
home: all
kind: how
status: in use
audience: public
updated: 2026-12-24
short: "A change goes from a short branch, by pull request, to a rehearsal copy, then to the live copy; a person merges each step, and what went live is written down."
sources:
  - url: https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md
    read: 2026-12-24
  - url: https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-001-how-a-change-travels.md
    read: 2026-12-24
  - url: https://claude.ai/artifact/LYvPPxnJMS4fKYhPA3GDaQ
    read: 2026-12-24
---

# How a change travels

A change goes from a short branch, by pull request, to a rehearsal copy, then to the live copy; a person merges each step, and what went live is written down.

## The road

- Pull the latest copy, then work on a short branch, from preview where the repository has one and from main where it does not. ([Working with the fleet](https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md), read 2026-12-24)

- Open a pull request that says what changes and why, one subject at a time. ([Working with the fleet](https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md), read 2026-12-24)

- A person with the role reads it and merges it. ([SOP-OPS-001](https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-001-how-a-change-travels.md), read 2026-12-24)

- A pull request titled Promote carries preview into main, the live copy. ([SOP-OPS-001](https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-001-how-a-change-travels.md), read 2026-12-24)

- Where there is a public twin, only the listed pages are copied to it, after a check has read them. ([SOP-OPS-001](https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-001-how-a-change-travels.md), read 2026-12-24)

- A change that goes live gets a changelog entry in plain words. ([How drasticstatic builds](https://claude.ai/artifact/LYvPPxnJMS4fKYhPA3GDaQ), read 2026-12-24)

## Related

- [[how/who-merges]]
- [[how/what-may-be-public]]
