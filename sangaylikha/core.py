"""
sangaylikha/core.py
Core tree generation and markdown output.
"""

from __future__ import annotations

import os

from sangaylikha.ignore import should_ignore, should_include


def generate_tree(
    start_path: str,
    ignore_patterns: set[str],
    include_name: str | None = None,
    include_patterns: set[str] | None = None,
) -> list[str]:
    """Bumuo ng tree lines para sa `start_path`.

    Priority (v0.6.0):
    1. include_name (output file — force include by basename)
    2. include_patterns (-i/--isama — force include by pattern)
    3. ignore_patterns (DEFAULT_IGNORE + .gitignore + -w)

    Ang `include_name` ay special case para sa `--isama-resulta`
    (output file inclusion). Ang `include_patterns` ay para sa
    `-i/--isama` (general force-include).

    Ang mga symlink ay ipinapakita kasama ang ``-> target`` marker pero
    HINDI sinusundan — para maiwasan ang infinite loop sa circular symlinks.
    Ang top-level na ``start_path`` mismo (kung symlink man) ay sinusundan
    pa rin, dahil iyon ang tahasang hiniling ng user.

    Ang `rel_path` ay idinadaan sa recursive calls para sa path-based
    pattern matching (v0.6.0). Ito ay relative sa `start_path` — ang
    root entry ay may `rel_path = entry`, ang nested ay
    `rel_path = "parent/child"`.
    """
    lines: list[str] = []
    include_patterns = include_patterns or set()

    def walk(dir_path: str, prefix: str = "", rel_prefix: str = "") -> None:
        try:
            entries = sorted(os.listdir(dir_path))
        except (PermissionError, FileNotFoundError):
            return

        # Priority check (v0.6.0): include_name > include_patterns > ignore
        # Ang `rel_path` ay kailangan para sa path-based matching —
        # ang basename-only matching ay hindi kayang i-distinguish ang
        # `assets/img/file.png` sa `other/img/file.png`.
        filtered = []
        for e in entries:
            rel_path = f"{rel_prefix}/{e}" if rel_prefix else e
            if include_name and e == include_name:
                filtered.append(e)
            elif include_patterns and should_include(e, include_patterns, rel_path):
                filtered.append(e)
            elif not should_ignore(e, ignore_patterns, rel_path):
                filtered.append(e)

        for i, entry in enumerate(filtered):
            full = os.path.join(dir_path, entry)
            rel_path = f"{rel_prefix}/{entry}" if rel_prefix else entry
            is_last = i == len(filtered) - 1
            connector = "└── " if is_last else "├── "

            # Symlink: ipakita pero huwag sundan (iwas infinite loop)
            # Ito ay naayos sa v0.2.1 pagkatapos ng dogfooding —
            # ang circular symlink (A/back_ref -> A) ay nag-hang dati.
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
                walk(full, prefix + extension, rel_path)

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
