"""Check repository links and basic RimWorld package structure offline."""

import re
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
errors = []
ids = set()
packages = sorted(root.glob("mods/*/package"))
for doc in [*root.glob("*.md"), *root.glob("docs/**/*.md"), *root.glob("mods/**/*.md")]:
    for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
        if link.startswith(("https://", "http://", "#", "mailto:")):
            continue
        target = (doc.parent / link.split("#")[0]).resolve()
        if not target.is_relative_to(root) or not target.exists():
            errors.append(f"{doc.relative_to(root)}: broken link {link}")

for package in packages:
    about = package / "About/About.xml"
    if not about.is_file():
        errors.append(f"Missing {about.relative_to(root)}")
    for path in sorted(package.rglob("*.xml")):
        try:
            tree = ET.parse(path)
        except (ET.ParseError, LookupError) as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
            continue
        if path == about:
            key = tree.findtext("packageId", "").strip().lower()
            if not key or key in ids:
                errors.append(f"{path.relative_to(root)}: missing or duplicate packageId")
            ids.add(key)

if errors:
    raise SystemExit("\n".join(errors))
print(f"Offline checks passed. Packages found: {len(packages)}")
