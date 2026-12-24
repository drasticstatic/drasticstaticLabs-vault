# Go live

For Christopher to run. Until then this repository is only on the iMac. The first line makes it **public at once**, with its whole history.

```sh
cd ~/drasticstaticLabs/drasticstaticLabs-vault && python3 scripts/check.py --live && gh repo create drasticstatic/drasticstaticLabs-vault --public --source . --push --description "🗝️ What sixteen homes say about themselves in public: one note each, every fact with its address and the day it was read. An Obsidian vault your own Claude can read. 🌱"
```

Then merge commits only, and the topics:

```sh
sh ~/code/my-template/scripts/set-merge-methods.sh --fix drasticstatic/drasticstaticLabs-vault
gh repo edit drasticstatic/drasticstaticLabs-vault --add-topic obsidian-vault,knowledge-base,markdown,claude,open-source
```

Yours to decide first:

- **The same homes everywhere.** Check that the public page [How drasticstatic builds](https://claude.ai/artifact/LYvPPxnJMS4fKYhPA3GDaQ) names the same homes as this vault, and publish its newest version first if it does not.
- **A licence.** None is set, so all rights are reserved until you choose one. The homes' quoted words stay theirs under any licence.
