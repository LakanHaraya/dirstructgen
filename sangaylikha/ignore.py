"""
sangaylikha/ignore.py
Ignore rule handling for sangaylikha.
"""

from __future__ import annotations

import fnmatch
import os

# ============================================================
# DEFAULT_IGNORE — Safe defaults
#
# Layunin: karaniwang development artifacts na hindi kailangang
# ipakita sa tree documentation. Pinagsasama sa:
#   - root .gitignore (kung may)
#   - -w/--balewala custom patterns
#
# --huwag-gitignore ay HINDI nag-aalis nito. Ang flag na iyon
# ay para sa .gitignore loading lang. Ito ay documented sa
# README (v0.6.0 clarification).
#
# BAKIT may `.pio`? — PlatformIO (LNDH) build artifacts. Kung wala
# ito, lalabas ang `.pio/build/*.o` sa bawat tree — sobrang ingay
# para sa documentation purposes.
#
# BAKIT may `.vscode`? — IDE config. Hindi bahagi ng project
# structure na karaniwang idinodokumento. Kung gusto mong isama
# (hal. para sa team setup docs), gamitin ang `-i .vscode`
# (force-include, v0.6.0).
# ============================================================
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
    """Load simple patterns from root .gitignore (comments ignored).

    Limitasyon (v0.6.0): root-only. Hindi binabasa ang nested
    `.gitignore` sa subdirectories. Ito ay documented limitation;
    ipinagpaliban sa v0.7.0 kung may tunay na pangangailangan.

    BAKIT root-only? — Ang LundayHangin dogfooding (2026-12-25)
    ay walang nested `.gitignore` sa code directories (lib/, src/,
    test/). Ang nakita sa `.venv/` ay irrelevant. Alinsunod sa
    LNDH philosophy: hindi mag-iimplement hangga't walang tunay
    na pangangailangan.
    """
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


# ============================================================
# _match_path — Single-segment path matching (Git-like)
#
# BAKIT may sariling function (hindi fnmatch direktang)?
#   Ang `fnmatch.fnmatch("src/sub/app.log", "src/*.log")` ay True
#   dahil ang `*` ay tumutugma sa `/` din sa fnmatch. Pero sa Git
#   ignore semantics, HINDI tumutugma ang `src/*.log` sa
#   `src/sub/app.log` — single level lang.
#
# SOLUSYON: hatiin sa `/` segments, i-match ang bawat segment
# gamit ang fnmatch. Kung magkaiba ang bilang ng segments, False.
#
# HALIMBAWA:
#   _match_path("src/app.log", "src/*.log")       → True
#   _match_path("src/sub/app.log", "src/*.log")   → False
#   _match_path("src/lib", "src/lib")             → True
#   _match_path("src/lib", "src/lib/extra")       → False
#
# Hindi ito sumusuporta ng `**` (any depth). Ang `fnmatch` ay
# walang `**` support. Ang custom implementation ay ~150 linya.
# Ipinagpaliban sa v0.7.0 kung may tunay na pangangailangan.
# ============================================================
def _match_path(rel_path: str, pattern: str) -> bool:
    """Single-segment path match (Git-like: * does not cross /)."""
    path_parts = rel_path.split("/")
    pattern_parts = pattern.split("/")
    if len(path_parts) != len(pattern_parts):
        return False
    return all(fnmatch.fnmatch(p, pat) for p, pat in zip(path_parts, pattern_parts, strict=True))


# ============================================================
# _matches_any — Unified pattern matcher
#
# Ito ang core ng pattern matching — ginagamit ng should_ignore()
# at (sa commit 2, v0.6.0-uswag) should_include(). Ang semantics ay Git-like:
#
#   - No slash: basename match (anywhere in tree)
#       Halimbawa: "*.log", "file.txt", "build"
#
#   - With slash: root-relative path match (single-level)
#       Halimbawa: "src/file.txt", "src/*.log"
#
#   - Leading slash: root-only match (exact)
#       Halimbawa: "/file.txt" (root file.txt lang, hindi subdir)
#
# BACKSLASH NORMALIZATION (v0.6.0):
#   Sa Windows, ang path ay `src\file.txt`. Ang pattern
#   `src\file.txt` ay pareho ng `src/file.txt`. I-normalize ang
#   lahat sa `/` bago mag-match — ito ay para gumagana ang
#   parehong pattern sa lahat ng platforms.
# ============================================================
def _matches_any(name: str, rel_path: str, patterns: set[str]) -> bool:
    """Git-like pattern matching. See _matches_any docs."""
    for pattern in patterns:
        # I-normalize ang backslash (Windows path separator → forward slash)
        normalized = pattern.replace("\\", "/")
        if "/" in normalized:
            if normalized.startswith("/"):
                # Root-only match (exact)
                if rel_path == normalized[1:]:
                    return True
            elif _match_path(rel_path, normalized):
                return True
        else:
            # Basename match (anywhere in tree)
            if fnmatch.fnmatch(name, normalized):
                return True
    return False


def should_ignore(name: str, patterns: set[str], rel_path: str = "") -> bool:
    """True kung tumutugma ang name o rel_path sa alinmang ignore pattern.

    Git-like semantics (v0.6.0):
    - No slash: basename match
    - With slash: root-relative path match
    - Leading slash: root-only match
    - Backslash normalized to forward slash

    Backward compat: kung walang rel_path, ang basename match pa rin
    ay gumagana — old code (pre-v0.6.0) na tumatawag ng
    should_ignore(name, patterns) ay tuloy-tuloy.
    """
    return _matches_any(name, rel_path, patterns)


def should_include(name: str, patterns: set[str], rel_path: str = "") -> bool:
    """True kung tumutugma ang name o rel_path sa alinmang include pattern.

    Ginagamit para sa `-i/--isama` (force-include) — overrides
    lahat ng ignore patterns (DEFAULT_IGNORE, .gitignore, -w).

    Semantics: pareho ng should_ignore() — Git-like pattern matching.

    Ito ay per-entry filter, hindi path traversal. Kung ang
    parent directory ay ignored, hindi narating ang child —
    kaya hindi ito ma-force-include ng `-i`. Workaround:
    i-include din ang parent (hal. `-i .vscode -i .vscode/settings.json`).
    Ito ay documented limitation; wala pang negation (`!pattern`)
    support (deferred sa v0.7.0).
    """
    return _matches_any(name, rel_path, patterns)
