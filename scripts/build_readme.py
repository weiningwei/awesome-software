"""Build the badge-free README index from category Markdown files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
STAMP = ROOT / "LAST_REFRESH.txt"
# Order follows everyday usage frequency; insert new categories next to related ones.
CATEGORIES = [
    ("截图与录屏", "lists/screenshot-recording.md"),
    ("剪贴板", "lists/clipboard.md"),
    ("文件搜索与启动", "lists/search-launch.md"),
    ("识别与翻译", "lists/recognition-translation.md"),
    ("局域网传输", "lists/local-transfer.md"),
    ("远程桌面", "lists/remote-desktop.md"),
    ("网络代理", "lists/network-proxy.md"),
    ("桌面与输入", "lists/desktop-input.md"),
    ("系统工具", "lists/system.md"),
    ("系统维护", "lists/maintenance.md"),
    ("下载", "lists/download.md"),
    ("开发工具", "lists/development.md"),
    ("字体", "lists/fonts.md"),
    ("AI 工具", "lists/ai.md"),
    ("视频与直播", "lists/video-live.md"),
    ("音乐", "lists/music.md"),
    ("图片", "lists/images.md"),
    ("文档与阅读", "lists/documents.md"),
    ("健康", "lists/health.md"),
]
ENTRY = re.compile(r"^\|\s*(\[[^\]]+\]\([^)]+\))\s*\|[^|]*\|[^|]*\|[^|]*\|(.*)\|\s*$")
BACK_TO_TOC = "[↑ 回到目录](#分类)"


def slug(text: str) -> str:
    """Approximate GitHub's heading anchor format (lowercase, punctuation dropped, spaces hyphenated)."""
    text = re.sub(r"[^\w\- ]", "", text.lower().strip(), flags=re.UNICODE)
    return text.replace(" ", "-")


def last_refresh() -> str:
    """UTC date of the most recent release-date refresh, if recorded."""
    try:
        return STAMP.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return ""


def index_lines(path: str) -> tuple[list[str], int, list[tuple[str, int]]]:
    lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
    result: list[str] = []
    subs: list[tuple[str, int]] = []
    count = 0
    current: int | None = None
    for line in lines:
        if line.startswith("## "):
            heading = line[3:].strip()
            result.extend((f"#### [{heading}]({path}#{slug(heading)})", ""))
            subs.append((heading, 0))
            current = len(subs) - 1
        elif match := ENTRY.match(line):
            result.append(f"- {match.group(1)} - {match.group(2).strip()}")
            count += 1
            if current is not None:
                name, sub_count = subs[current]
                subs[current] = (name, sub_count + 1)
    if not count:
        raise ValueError(f"No software entries found in {path}")
    return result, count, [sub for sub in subs if sub[1]]


def build() -> str:
    sections = []
    for name, path in CATEGORIES:
        entries, count, subs = index_lines(path)
        sections.append((name, path, entries, count, subs))
    total = sum(section[3] for section in sections)

    output = [
        "# awesome-software",
        "",
        "<!-- 由 scripts/build_readme.py 生成；请编辑 lists/*.md。 -->",
        "",
        "> 本文件由 `scripts/build_readme.py` 从 `lists/*.md` 生成，请勿直接编辑；新增或修改条目请修改 `lists/` 下的对应分类文件。",
        "",
    ]
    if stamp := last_refresh():
        output.extend((f"> 星标、版本与发布日期由每日 CI 自动刷新，最近一次刷新：{stamp} UTC。", ""))
    output.extend(
        [
            f"按功能整理的软件与字体清单，共收录 {total} 项。首页列出全部条目；"
            "目录点击可跳到对应分类；点击分类或子分类标题可打开分类页，查看星标、最新版本与发布日期。",
            "",
            "**怎么用**",
            "",
            "- 按用途找：分类按使用场景划分，例如截图看「截图与录屏」，清理看「系统维护」，Dock 与桌宠看「桌面与输入」。",
            "- 看版本：点击分类标题进入分类页，表格中列有 Stars、最新版本与发布日期。",
            "- 找具体软件：`Ctrl+F` 搜索名称或功能关键词；首页已平铺全部条目。",
            "- 看标签：简介末尾的反引号标签依次为平台与源码协议；协议留空表示仓库未声明或为专有软件。",
            "- 补充条目：格式与分类规则见 [贡献指南](CONTRIBUTING.md)。",
            "",
            "## 分类",
            "",
        ]
    )
    for name, path, _, _, subs in sections:
        anchor = name.lower().replace(" ", "-")
        output.append(f"- [{name}](#{anchor})")
        for sub, _ in subs:
            output.append(f"  - [{sub}](#{slug(sub)})")
    output.extend(("", "## 软件与字体清单", ""))
    for name, path, entries, _, _ in sections:
        output.extend((f"### [{name}]({path})", "", BACK_TO_TOC, "", *entries, ""))
    output.extend(
        (
            "## 相关资源",
            "",
            "软件下载站、系统镜像下载站与资料合集见 [相关资源](RESOURCES.md)。",
            "",
            "## 贡献",
            "",
            "欢迎推荐好用的开源或免费软件。添加条目的格式与分类规则请阅读 [贡献指南](CONTRIBUTING.md)。",
            "",
        )
    )
    return "\n".join(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if README.md is out of date")
    args = parser.parse_args()
    target = ROOT / "README.md"
    generated = build()
    if args.check:
        if target.read_text(encoding="utf-8") != generated:
            parser.exit(1, "README.md is out of date; run python scripts/build_readme.py\n")
        print("README.md is up to date")
    else:
        target.write_text(generated, encoding="utf-8", newline="\n")
        print("Updated README.md")


if __name__ == "__main__":
    main()
