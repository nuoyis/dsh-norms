#!/usr/bin/env python3
"""在工作区外（或当前目录）创建标准项目骨架。

用法：
    python toolkit/new_project.py <项目目录> [--name 项目名]

生成：AGENTS.md、生成文档/、生成代码/、图/、工具包/{python,json,java}/
已有文件不覆盖。
"""

from __future__ import annotations

import argparse
from pathlib import Path

TEMPLATE = Path(__file__).with_name("AGENTS.template.md")
LANG_DIRS = ("python", "json", "java")


def scaffold(root: Path, name: str) -> list[str]:
    """在 root 创建标准目录和 AGENTS.md，返回新建的相对路径。"""
    root = root.expanduser().resolve()
    created: list[str] = []
    dirs = [root / "生成文档", root / "生成代码", root / "图", root / "工具包"]
    dirs += [root / "工具包" / lang for lang in LANG_DIRS]
    for folder in dirs:
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            created.append(str(folder.relative_to(root)))

    agents = root / "AGENTS.md"
    if not agents.exists():
        text = TEMPLATE.read_text(encoding="utf-8") if TEMPLATE.exists() else "# <项目名>\n"
        agents.write_text(text.replace("<项目名>", name), encoding="utf-8")
        created.append("AGENTS.md")
    return created


def main(argv: list[str] | None = None) -> int:
    """命令行入口：解析参数并创建骨架。"""
    parser = argparse.ArgumentParser(description="创建标准项目骨架")
    parser.add_argument("target", nargs="?", default=".", help="项目目录，默认当前目录")
    parser.add_argument("--name", default="", help="项目名，默认取目录名")
    args = parser.parse_args(argv)

    root = Path(args.target)
    name = args.name.strip() or root.expanduser().resolve().name
    created = scaffold(root, name)
    if created:
        print("已创建：")
        for item in created:
            print(f"- {item}")
    else:
        print("目录已完整，未改动任何文件。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
