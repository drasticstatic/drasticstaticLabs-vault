---
title: "What a helper may do"
url: https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md
home: all
kind: how
status: in use
audience: public
updated: 2026-12-24
short: "An AI helper may read, edit on a branch, commit and open a pull request. It never merges, never force-pushes, and signs every commit."
sources:
  - url: https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md
    read: 2026-12-24
  - url: https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md
    read: 2026-12-24
  - url: https://claude.ai/artifact/LYvPPxnJMS4fKYhPA3GDaQ
    read: 2026-12-24
---

# What a helper may do

An AI helper may read, edit on a branch, commit and open a pull request. It never merges, never force-pushes, and signs every commit.

## May, and may not

- Everything up to the pull request is the helper's. Everything after it is a person's. ([Working with the fleet](https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md), read 2026-12-24)

- A helper never force-pushes, never approves its own pull request and never changes a repository's settings. ([Working with the fleet](https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md), read 2026-12-24)

- Every commit says which agent and which model made it, and in which session. ([the attribution spec](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md), read 2026-12-24)

- Nothing is deleted: a file that has had its day is moved or marked retired, and stays readable. ([How drasticstatic builds](https://claude.ai/artifact/LYvPPxnJMS4fKYhPA3GDaQ), read 2026-12-24)

- A helper from outside works the same way as the homes' own helpers. ([Working with the fleet](https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md), read 2026-12-24)

## Related

- [[how/who-merges]]
- [[how/how-a-change-travels]]
