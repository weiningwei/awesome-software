"""Validate lists/*.md formatting without touching the files.

Checks the five-column tables against CONTRIBUTING.md: header and separator,
badge-to-link consistency, static date badges, license and platform tags,
description punctuation, duplicate repositories and empty-cell placeholders.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LISTS = sorted((ROOT / "lists").glob("*.md"))
TICK = chr(96)

HEADER = "| 软件 | Stars | 版本 | 发布日期 | 简介 |"
SEPARATOR = "| --- | --- | --- | --- | --- |"
ROW = re.compile(r"^\|\s*\[([^\]]+)\]\((https?://[^)]+)\)\s*\|(.*)\|\s*$")
STARS = re.compile(r"^!\[GitHub Repo stars\]\(https://img\.shields\.io/github/stars/([^?)\s]+)\?([^)]*)\)$")
RELEASE = re.compile(r"^!\[GitHub Release\]\(https://img\.shields\.io/github/v/release/([^?)\s]+)\?([^)]*)\)$")
DATE = re.compile(r"^!\[Date\]\(https://img\.shields\.io/badge/(\d{4})--(\d{2})--(\d{2})-([0-9a-f]{6})\)$")
INVALID = re.compile(r"^!\[invalid\]\(https://img\.shields\.io/badge/invalid-lightgrey\)$")
TAG = re.compile(TICK + r"([^" + TICK + r"]+)" + TICK)
GITHUB = re.compile(r"^https?://github\.com/([^/]+)/([^/#?]+)")
PLATFORMS = {"Windows", "macOS", "Linux", "跨平台", "Android", "Web", "iOS"}
BAD_PARAMS = "label=&style=flat"


def main() -> int:
    errors: list[str] = []
    seen: dict[str, str] = {}
    total = 0

    for path in LISTS:
        lines = path.read_text(encoding="utf-8").splitlines()
        title = next((line[2:].strip() for line in lines if line.startswith("# ")), "")
        back = next((line for line in lines if line.startswith("[返回首页]")), "")
        if not title:
            errors.append(f"{path.name}: missing category title")
        if not back:
            errors.append(f"{path.name}: missing back link")
        has_header = False

        for number, line in enumerate(lines, 1):
            where = f"{path.name}:{number}"
            if line.startswith("## "):
                has_header = False
                continue
            if line.startswith("| 软件"):
                if line.strip() != HEADER:
                    errors.append(f"{where}: unexpected table header")
                if number >= len(lines) or lines[number].strip() != SEPARATOR:
                    errors.append(f"{where}: missing or malformed separator")
                has_header = True
                continue
            if not line.startswith("| ["):
                continue

            total += 1
            if not has_header:
                errors.append(f"{where}: row outside a table")
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) != 5:
                errors.append(f"{where}: expected 5 columns, found {len(cells)}")
                continue
            name, stars, version, date, desc = cells
            row = ROW.match(line)
            if not row:
                errors.append(f"{where}: malformed name link")
                continue
            label, url = row.group(1), row.group(2)

            if desc.startswith(" ") or desc.endswith(" "):
                errors.append(f"{where} [{label}]: leading/trailing space in description")
            if "  " in desc:
                errors.append(f"{where} [{label}]: double space in description")
            tags = TAG.findall(desc)
            if tags:
                if not desc.endswith(TICK):
                    errors.append(f"{where} [{label}]: description must end with its tags")
                body = TAG.sub("", desc).strip()
                if not body.endswith("。"):
                    errors.append(f"{where} [{label}]: description must end with a full stop")
                if not any(tag in PLATFORMS for tag in tags):
                    errors.append(f"{where} [{label}]: missing platform tag")
            else:
                errors.append(f"{where} [{label}]: missing platform/license tags")
            if any(cell in {"-", "无", "N/A"} for cell in cells):
                errors.append(f"{where} [{label}]: use an empty cell instead of a placeholder")

            match = GITHUB.match(url)
            repo = ""
            if match:
                repo = f"{match.group(1)}/{match.group(2)}"
                if repo.endswith(".git"):
                    repo = repo[:-4]
                if repo.lower() in seen:
                    errors.append(f"{where} [{label}]: duplicate of {seen[repo.lower()]}")
                else:
                    seen[repo.lower()] = where

            if repo:
                if stars and not INVALID.match(stars) and not STARS.match(stars):
                    errors.append(f"{where} [{label}]: malformed stars badge")
                stars_match = STARS.match(stars)
                if stars_match:
                    if stars_match.group(1).lower() != repo.lower():
                        errors.append(f"{where} [{label}]: stars badge points at {stars_match.group(1)}")
                    if stars_match.group(2) != BAD_PARAMS:
                        errors.append(f"{where} [{label}]: stars badge parameters must be {BAD_PARAMS}")
                if not stars:
                    errors.append(f"{where} [{label}]: missing stars badge")
                release_match = RELEASE.match(version)
                if release_match:
                    if release_match.group(1).lower() != repo.lower():
                        errors.append(f"{where} [{label}]: release badge points at {release_match.group(1)}")
                    if release_match.group(2) != BAD_PARAMS:
                        errors.append(f"{where} [{label}]: release badge parameters must be {BAD_PARAMS}")
                elif version:
                    errors.append(f"{where} [{label}]: version column must hold a release badge")
                date_match = DATE.match(date)
                if date:
                    if not date_match:
                        errors.append(f"{where} [{label}]: date must be a static date badge")
                    elif date_match.group(4) != "1a7f37":
                        errors.append(f"{where} [{label}]: date badge colour must be 1a7f37")
                if bool(version) != bool(date):
                    errors.append(f"{where} [{label}]: version and date must be filled together")
            else:
                if stars or version or date:
                    errors.append(f"{where} [{label}]: non-GitHub rows must not use GitHub badges")

    if errors:
        print(f"{len(errors)} formatting problem(s) in {len(LISTS)} list files:")
        for error in errors:
            print(f"  {error}")
        return 1
    print(f"lists OK: {total} entries in {len(LISTS)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
