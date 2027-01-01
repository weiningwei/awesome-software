# Repository Guidelines

## Project Structure & Module Organization

This repository is a curated Markdown directory rather than an executable application:

- `lists/*.md` contains the editable software entries, organized by functional category and subcategory.
- `README.md` is the generated, badge-free index built from `lists/*.md`, grouped by category and subcategory.
- `LAST_REFRESH.txt` records the UTC timestamp of the latest release-date refresh; it is read by `build_readme.py` and maintained by CI.
- `scripts/check_lists.py` validates list formatting offline.
- `scripts/refresh_dates.py` updates version and release-date badges and rewrites `LAST_REFRESH.txt`.
- `scripts/sort_entries.py` reorders each subcategory table by GitHub stars descending (skips `lists/fonts.md`; non-GitHub rows stay at the bottom).
- `scripts/build_readme.py` regenerates `README.md` using the fixed category order in `CATEGORIES` and the timestamp from `LAST_REFRESH.txt`.
- `.github/workflows/badges.yml` runs daily: refresh dates, sort by stars, rebuild `README.md`, then commit all changes.
- `.github/workflows/readme-check.yml` validates `lists/*.md` on PRs and rejects changes to `README.md` and `LAST_REFRESH.txt`; on pushes to `main` it sorts lists by stars, regenerates `README.md`, and commits both. Both workflows share the `main-writes` concurrency group.
- `CONTRIBUTING.md` is the authoritative reference for entry format, badges, categorization, and quality standards.
- `RESOURCES.md` lists download and mirror resources; `LICENSE` and `.gitignore` cover the repository itself.

There is no application build or test suite. Add or edit software only in the relevant category file and leave `README.md`, `LAST_REFRESH.txt`, and other generated files untouched: pull requests must not modify them because CI maintains them after merge.

## Build, Test, and Development Commands

Run these before submitting documentation changes:

```text
python scripts/check_lists.py
python scripts/build_readme.py --check
python scripts/refresh_dates.py --dry-run
python scripts/sort_entries.py --check
git diff --check
rg "软件名或仓库名" lists
```

- `check_lists.py` runs offline and checks five-column tables, badge/link consistency, platform and license tags, description punctuation, and duplicate repositories.
- `build_readme.py` can be run locally to preview the generated index; do not commit `README.md` in a pull request.
- `refresh_dates.py` and `sort_entries.py` query GitHub via `gh` (GraphQL batches by default), so they require network access and `gh` authentication. `refresh_dates.py` supports `--mode rest`, `--style dynamic`, and `--dry-run`.
- `git diff --check` catches whitespace errors; `rg` (ripgrep) helps prevent duplicate entries. If `rg` is unavailable, use `git grep` or editor search instead. Review the rendered Markdown and verify every external link manually when adding entries.

## Coding Style & Naming Conventions

Use UTF-8 Markdown with two-space-friendly readable wrapping and consistent list syntax. Software entries follow:

```markdown
| 软件 | Stars | 版本 | 发布日期 | 简介 |
| --- | --- | --- | --- | --- |
| [Official Name](https://github.com/owner/repo) | ![GitHub Repo stars](https://img.shields.io/github/stars/owner/repo?label=&style=flat) | ![GitHub Release](https://img.shields.io/github/v/release/owner/repo?label=&style=flat) | ![Date](https://img.shields.io/badge/YYYY--MM--DD-1a7f37) | 客观的一句话简介。 `平台` `SPDX-License` |
```

Each subcategory is a fixed five-column table: software, Stars, version, release date, description. Use the official software name linked to its repo, shields.io stars and version badges with `?label=&style=flat` plus a static green date badge (`![Date](https://img.shields.io/badge/YYYY--MM--DD-1a7f37)`, the latest Release date in UTC) in the three badge columns, and a concise factual description ending in `。`, followed by backtick platform/license labels such as `` `Windows` `` or `` `跨平台` ``. Repositories that only host installers or release assets without source code omit the license label and must end with `` `无源码` ``. Cells must not contain `|`; descriptions must stay on one line. Leave a cell empty when it does not apply (do not use `-`, `无`, or `N/A`), and use only the stars badge when the project has no GitHub Release. Non-GitHub projects do not use GitHub badges. Add new rows anywhere in the best-matching subcategory table; the push and daily workflows re-sort rows by stars. Never edit the generated README entries directly.

## Testing Guidelines

There is no test framework or coverage requirement. Validate structural correctness with `python scripts/check_lists.py`, `git diff --check`, duplicate searches, link checks, and a rendered Markdown review. Confirm that the project is open source or offers a free version and is not clearly archived, abandoned, or ad-supported/malicious.

## Commit & Pull Request Guidelines

Recent commits use concise documentation subjects, commonly `docs: ...` or Chinese descriptions such as `添加 ...`. Follow that style and describe the category change directly (for example, `docs: add ExampleApp to clipboard tools`). Pull requests should normally change only `lists/*.md`; leave `README.md` and `LAST_REFRESH.txt` to CI, and include no unrelated edits. Identify the added or changed software, explain its category choice, and follow `CONTRIBUTING.md`. Link an issue when one exists; screenshots are unnecessary for text-only changes.
