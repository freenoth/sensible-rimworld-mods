# Development workflow

Use Git and Python 3.10+. Run commands from the repository root. Keep main usable and make a focused commit per change. Include the ticket ID in the subject.

## Building a mod

1. Confirm the target build in the game's Version.txt. Inspect Data/Core/Defs for input identifiers and comparable recipes. For Aramid, also inspect the selected Combat Extended release's material and composite armor definitions. Record findings and exact tested versions in the brief.
2. Create mods/<slug>/package/About/About.xml with a stable package ID, author, supported versions and description. Use only tested versions for releases.
3. Group XML by purpose under Defs/ and keep original runtime art under Textures/. Put editable assets and attribution notes in the sibling art/ folder.
4. Run `python3 tools/check.py` and `git diff --check`. The checker covers relative Markdown links, package metadata presence, duplicate package IDs and XML syntax. It cannot resolve game references, confirm compatibility patches match a live mod version or validate balance.
5. Follow [local testing](testing.md). Keep the package self-contained and review its file list before staging a release.

## Local paths on the development machine

The detected game root is `~/.local/share/Steam/steamapps/common/RimWorld`. Check it again if Steam libraries change. Never edit Data/Core directly.
