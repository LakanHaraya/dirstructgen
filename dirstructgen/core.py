"""
dirstructgen/core.py
Core tree generation and markdown output.
"""

from __future__ import annotations

import os

from dirstructgen.ignore import should_ignore


def generate_tree(
    start_path: str,
    ignore_patterns: set[str],
    include_name: str | None = None,
) -> list[str]:
    """Bumuo ng tree lines para sa `start_path`.

    Ang mga symlink ay ipinapakita kasama ang ``-> target`` marker pero
    HINDI sinusundan — para iwasan ang infinite loop sa circular symlinks.
    Ang top-level na ``start_path`` mismo (kung symlink man) ay sinusundan
    pa rin, dahil iyon ang tahasang hiniling ng user.
    """
    lines: list[str] = []

    def walk(dir_path: str, prefix: str = "") -> None:
        try:
            entries = sorted(os.listdir(dir_path))
        except (PermissionError, FileNotFoundError):
            return

        filtered = [
            e
            for e in entries
            if (include_name and e == include_name) or not should_ignore(e, ignore_patterns)
        ]

        for i, entry in enumerate(filtered):
            full = os.path.join(dir_path, entry)
            is_last = i == len(filtered) - 1
            connector = "└── " if is_last else "├── "

            # Symlink: ipakita pero huwag sundan (iwas infinite loop)
            if os.path.islink(full):
                try:
                    target = os.readlink(full)
                    lines.append(prefix + connector + entry + " -> " + target)
                except OSError:
                    lines.append(prefix + connector + entry + " -> ?")
                continue

            lines.append(prefix + connector + entry)

            if os.path.isdir(full):
                extension = "    " if is_last else "│   "
                walk(full, prefix + extension)

    lines.append(os.path.basename(os.path.abspath(start_path)) + "/")
    walk(start_path)
    return lines


def save_markdown(tree_lines: list[str], output_file: str, title: str) -> None:
    """Isulat ang tree lines sa markdown file (lumilikha ng folder kung needed)."""
    out_dir = os.path.dirname(output_file)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"# {title}\n\n")
        f.write("```text\n")
        f.write("\n".join(tree_lines))
        f.write("\n```\n")
