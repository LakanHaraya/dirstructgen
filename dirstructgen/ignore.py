"""
dirstructgen/ignore.py
Ignore rule handling for dirstructgen.
"""

from __future__ import annotations

import fnmatch
import os

# Safe defaults — ginagamit kapag walang .gitignore o may --no-gitignore
DEFAULT_IGNORE: set[str] = {
    # Version control
    ".git",
    ".svn",
    ".hg",
    # Python
    "__pycache__",
    "*.pyc",
    "*.pyo",
    "*.egg-info",
    ".venv",
    "venv",
    "env",
    # Node
    "node_modules",
    # IDEs
    ".idea",
    ".vscode",
    # OS
    ".DS_Store",
    "Thumbs.db",
    # PlatformIO — mahalaga para sa LNDH
    ".pio",
    # Build outputs
    "build",
    "dist",
}


def load_gitignore(root: str) -> set[str]:
    """Load simple patterns from root .gitignore (comments ignored)."""
    path = os.path.join(root, ".gitignore")
    if not os.path.exists(path):
        return set()

    patterns: set[str] = set()
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                patterns.add(line.rstrip("/"))
    except OSError:
        return set()

    return patterns


def should_ignore(name: str, patterns: set[str]) -> bool:
    """True kung tumutugma ang `name` sa alinmang pattern (may glob support)."""
    return any(fnmatch.fnmatch(name, pattern) for pattern in patterns)
