#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
install_skills.py — OPC-AI-OS Cross-Platform Zero-Dependency Skill Installer
Deploys 180 ad-free domain skills to Claude Code (~/.claude/skills),
Codex/Cursor/Agents (~/.agents/skills), WorkBuddy (~/.workbuddy/skills), or a custom path.
Author: Keyang Lei · Dayan Systems (https://dayanqianji.com/) · MIT License
"""

import argparse
import pathlib
import shutil
import sys

TARGETS = {
    "claude": pathlib.Path.home() / ".claude" / "skills",
    "agents": pathlib.Path.home() / ".agents" / "skills",
    "cursor": pathlib.Path.home() / ".cursor" / "skills",
    "codex": pathlib.Path.home() / ".agents" / "skills",
    "workbuddy": pathlib.Path.home() / ".workbuddy" / "skills",
}


def install_skills(skill_filter=None, agent="agents", dest_override=None, dry_run=False):
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    skills_src = repo_root / "skills"
    if not skills_src.is_dir():
        raise FileNotFoundError(f"Skills directory not found: {skills_src}")

    dest_root = pathlib.Path(dest_override).expanduser().resolve() if dest_override else TARGETS[agent]
    selected = []
    for sdir in sorted(skills_src.iterdir()):
        if not (sdir / "SKILL.md").is_file():
            continue
        if skill_filter and sdir.name not in skill_filter:
            continue
        selected.append(sdir)

    if not selected:
        print("⚠️ No matching skills found. Run `python3 scripts/dayan_skill_finder.py` to search.")
        return 1

    if not dry_run:
        dest_root.mkdir(parents=True, exist_ok=True)

    for sdir in selected:
        target_dir = dest_root / sdir.name
        if dry_run:
            print(f"[DRY-RUN] {sdir.name} -> {target_dir}")
        else:
            if target_dir.exists():
                shutil.rmtree(target_dir)
            shutil.copytree(sdir, target_dir)

    print("=" * 74)
    print(f"✅ OPC-AI-OS installed {len(selected)} ad-free skills -> {dest_root}")
    print("MIT License · Keyang Lei · Dayan Systems (https://dayanqianji.com/)")
    print("=" * 74)
    return 0


def main():
    parser = argparse.ArgumentParser(description="OPC-AI-OS 180 Ad-Free Domain Skills Installer")
    parser.add_argument("skills", nargs="*", help="Optional skill slugs (installs all 180 when omitted)")
    parser.add_argument("--agent", choices=sorted(TARGETS.keys()), default="agents", help="Target agent client")
    parser.add_argument("--dest", default=None, help="Custom target directory")
    parser.add_argument("--dry-run", action="store_true", help="Preview destinations without writing")
    args = parser.parse_args()
    sys.exit(install_skills(set(args.skills) if args.skills else None, args.agent, args.dest, args.dry_run))


if __name__ == "__main__":
    main()
