"""
sangaylikha/cli.py
Command-line interface for sangaylikha.
"""

from __future__ import annotations

import argparse
import os
import sys

from sangaylikha import i18n
from sangaylikha.core import generate_tree, save_markdown
from sangaylikha.help import (
    print_context_help,
    print_full_help,
    print_option_help,
    print_quick_help,
    print_version,
)
from sangaylikha.ignore import DEFAULT_IGNORE, load_gitignore


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=i18n._("app.tagline"),
        add_help=False,
    )
    parser.add_argument(
        "-l",
        "--landas",
        "--path",
        dest="path",
        default=".",
        help=i18n._("opt.path"),
    )
    parser.add_argument(
        "-r",
        "--resulta",
        "--output",
        dest="output",
        default="DIREKTORYO.md",
        help=i18n._("opt.output"),
    )
    parser.add_argument(
        "-w",
        "--balewala",
        "--ignore",
        dest="ignore",
        nargs="*",
        default=[],
        help=i18n._("opt.ignore"),
    )
    # --------------------------------------------------------
    # -i, --isama — Force-include patterns (v0.6.0)
    #
    # BAKIT may bagong flag?
    #   Sa dogfooding ng LundayHangin (2026-12-25), natuklasan na
    #   hindi ma-include ang `.vscode/` (nasa DEFAULT_IGNORE).
    #   Ang `-i .vscode` ay force-include — overrides lahat ng
    #   ignore patterns.
    #
    # BAKIT `-i` (dating `--ignore` sa v0.2.1)?
    #   Available na ang `-i` pagkatapos ng v0.3.0 (rename sa
    #   `-w/--balewala`). Ang `isama` = Filipino para sa "include".
    #   Natural pairing: `-w balewala` (exclude) vs `-i isama` (include).
    #
    # BAKIT may `--isama-resulta` na? Hindi ba conflict?
    #   Hindi — `--isama` ay tumatanggap ng arguments (`-i foo`),
    #   `--isama-resulta` ay boolean flag. Magkaibang argparse
    #   entry, walang conflict. Ang name lang ay similar prefix.
    # --------------------------------------------------------
    parser.add_argument(
        "-i",
        "--isama",
        dest="include",
        nargs="*",
        default=[],
        help=i18n._("opt.include"),
    )
    parser.add_argument(
        "-p",
        "--pamagat",
        "--title",
        dest="title",
        default=None,
        help=i18n._("opt.title"),
    )
    parser.add_argument(
        "--huwag-gitignore",
        "--no-gitignore",
        dest="no_gitignore",
        action="store_true",
        help=i18n._("opt.no_gitignore"),
    )
    parser.add_argument(
        "--isama-resulta",
        "--include-output",
        dest="include_output",
        action="store_true",
        help=i18n._("opt.include_output"),
    )
    parser.add_argument(
        "-k",
        "--wika",
        "--lang",
        dest="lang",
        default="auto",
        help=i18n._("opt.lang"),
    )
    parser.add_argument(
        "--masalita",
        "--verbose",
        dest="verbose",
        action="store_true",
        help=i18n._("opt.verbose"),
    )
    parser.add_argument(
        "-v",
        "--bersiyon",
        "--version",
        dest="version",
        action="store_true",
        help=i18n._("opt.version"),
    )
    parser.add_argument(
        "-t",
        "-h",
        "--tulong",
        "--help",
        dest="help",
        action="store_true",
        help=i18n._("opt.help"),
    )
    return parser


def _configure_language(argv: list[str]) -> None:
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("-k", "--wika", "--lang", dest="lang", default="auto")
    pre_args, _ = pre.parse_known_args(argv)

    lang = pre_args.lang if pre_args.lang != "auto" else i18n.detect_language()
    if not i18n.set_language(lang):
        i18n.set_language("fil")


def _handle_help(argv: list[str]) -> bool:
    for i, tok in enumerate(argv):
        if tok in ("-t", "-h", "--tulong", "--help"):
            following = argv[i + 1] if i + 1 < len(argv) else None
            if following and not following.startswith("-"):
                print_option_help(following)
            else:
                print_full_help()
            return True
    return False


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]

    # Register locales (side effect)
    from sangaylikha import locales  # noqa: F401

    _configure_language(argv)

    if argv and argv[0] == "?":
        print_quick_help()
        return 0

    if _handle_help(argv):
        return 0

    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.version:
        print_version()
        return 0

    if not os.path.exists(args.path):
        print(i18n._("error.path_not_found", path=args.path), file=sys.stderr)
        return 1
    if not os.path.isdir(args.path):
        print(i18n._("error.path_not_dir", path=args.path), file=sys.stderr)
        return 1

    # Build ignore set
    patterns = set(DEFAULT_IGNORE)
    if not args.no_gitignore:
        patterns |= load_gitignore(args.path)
    patterns |= set(args.ignore)

    # Build include patterns (v0.6.0) — force-include overrides
    # lahat ng ignore patterns. Priority check ay nasa core.py.
    include_patterns = set(args.include) if args.include else None

    # Include/exclude output file
    output_name = os.path.basename(args.output)
    if args.include_output:
        include_name = output_name
    else:
        patterns = patterns | {output_name}
        include_name = None

    if args.verbose:
        print_context_help(args)

    tree = generate_tree(
        args.path,
        patterns,
        include_name=include_name,
        include_patterns=include_patterns,
    )
    title = args.title or i18n._("default.title")
    save_markdown(tree, args.output, title)
    print(i18n._("success.created", path=args.output))
    return 0
