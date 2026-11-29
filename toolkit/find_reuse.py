#!/usr/bin/env python3
"""在公共库 pypub 和项目 toolkit 中查找可复用的函数/类。

用法：
    python toolkit/find_reuse.py 关键词 [--toolkit 目录]

只读，不改任何文件。
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

DEF_RE = re.compile(r"^\s*(?:async\s+)?(?:def|class)\s+([A-Za-z_]\w*)")


def workspace_root(start: Path) -> Path:
    """从脚本位置向上找包含 python-public 的工作区根。"""
    for parent in [start, *start.parents]:
        if (parent / "python-public" / "pypub").is_dir():
            return parent
    return start.parent


def scan(root: Path, keyword: str, limit: int = 40) -> list[tuple[str, int, str]]:
    """在 root 下的 .py 文件里找名字含关键词的 def/class。"""
    hits: list[tuple[str, int, str]] = []
    if not root.is_dir():
        return hits
    for file in sorted(root.rglob("*.py")):
        if any(part in {"__pycache__", "out", "archive"} for part in file.parts):
            continue
        try:
            lines = file.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        for number, line in enumerate(lines, 1):
            match = DEF_RE.match(line)
            if match and keyword.lower() in match.group(1).lower():
                hits.append((str(file), number, line.strip()))
                if len(hits) >= limit:
                    return hits
    return hits


def main(argv: list[str] | None = None) -> int:
    """命令行入口：解析关键词并打印命中。"""
    parser = argparse.ArgumentParser(description="查找 pypub / toolkit 中可复用的函数")
    parser.add_argument("keyword", help="函数或类名里的关键词")
    parser.add_argument("--toolkit", default="", help="项目 toolkit 目录，默认 ./toolkit")
    parser.add_argument("--limit", type=int, default=40)
    args = parser.parse_args(argv)

    workspace = workspace_root(Path(__file__).resolve())
    roots = [("公共库", workspace / "python-public" / "pypub")]
    toolkit = Path(args.toolkit).expanduser() if args.toolkit else Path.cwd() / "toolkit"
    roots.append(("项目工具包", toolkit))

    total = 0
    for label, root in roots:
        hits = scan(root, args.keyword, args.limit)
        print(f"[{label}] {root}")
        if not hits:
            print("  （没有命中）")
            continue
        for file, number, line in hits:
            print(f"  {file}:{number}: {line}")
        total += len(hits)
    if total == 0:
        print("\n两边都没有，按项目规则在 toolkit/<语言>/<操作>/ 新建。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
