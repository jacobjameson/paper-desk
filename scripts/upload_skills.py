"""Upload every skill folder in skills/ to the Claude API and write skills.json.

Usage:  ANTHROPIC_API_KEY=... python scripts/upload_skills.py
Re-running uploads a new version of skills already listed in skills.json.
"""
import json
import pathlib
import re

import anthropic
from anthropic.lib import files_from_dir

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = ROOT / "skills.json"


def front_matter(skill_md: pathlib.Path) -> dict:
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip().strip("\"'")
    return out


def main() -> None:
    client = anthropic.Anthropic()
    config = json.loads(CONFIG.read_text()) if CONFIG.exists() else {"skills": []}
    known = {s["folder"]: s for s in config.get("skills", []) if "folder" in s}

    for folder in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
        skill_md = folder / "SKILL.md"
        if not skill_md.exists():
            print(f"skip {folder.name}: no SKILL.md")
            continue
        missing = sorted({ref for ref in re.findall(r"references/[\w.-]+\.md", skill_md.read_text(encoding="utf-8"))
                          if not (folder / ref).exists()})
        if missing:
            print(f"skip {folder.name}: SKILL.md refers to files that are not in the folder: {', '.join(missing)}")
            continue
        meta = front_matter(skill_md)
        name = meta.get("name", folder.name)
        if folder.name in known and not known[folder.name].get("skill_id"):
            skill = client.skills.create(files=files_from_dir(str(folder)))
            known[folder.name]["skill_id"] = skill.id
            print(f"created {name}: {skill.id}")
        elif folder.name in known:
            client.skills.versions.create(
                skill_id=known[folder.name]["skill_id"], files=files_from_dir(str(folder))
            )
            print(f"updated {name}")
        else:
            skill = client.skills.create(files=files_from_dir(str(folder)))
            known[folder.name] = {
                "folder": folder.name,
                "skill_id": skill.id,
                "name": name,
                "label": name.replace("-", " ").capitalize(),
                "description": meta.get("description", "")[:200],
                "anthropic_skills": [],
                "instructions": "",
            }
            print(f"created {name}: {skill.id}")

    config["skills"] = list(known.values())
    CONFIG.write_text(json.dumps(config, indent=2) + "\n")
    print(f"wrote {CONFIG.name}. Edit 'label' and 'instructions' there if you like, then commit.")


if __name__ == "__main__":
    main()
