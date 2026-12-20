"""
dirstructgen/help.py
Help display functions.
"""

from __future__ import annotations

from dirstructgen.i18n import _
from dirstructgen.version import __version__


def _header(title: str) -> None:
    print()
    print("=" * 52)
    print(f"  {title}")
    print("=" * 52)
    print()


def print_quick_help() -> None:
    _header(_("help.quick.title"))
    print(f"  {_('help.quick.subtitle')}\n")
    print(_("help.quick.usage_header"))
    print("    dirstructgen")
    print("    dirstructgen -p src/")
    print("    dirstructgen -o docs/STRUCTURE.md")
    print("    dirstructgen --lang fil --landas src/")
    print()
    print(_("help.quick.flags_header"))
    print("    -p, --path, --landas       " + _("opt.path"))
    print("    -o, --output, --labas      " + _("opt.output"))
    print("    -i, --ignore, --balewala   " + _("opt.ignore"))
    print("    -t, --title, --pamagat     " + _("opt.title"))
    print()
    print(_("help.quick.more_header"))
    print("    dirstructgen --help")
    print("    dirstructgen --help path")
    print("    dirstructgen --version")
    print()


def print_full_help() -> None:
    _header(_("help.full.title"))
    print(_("help.full.description"))
    print()
    print(_("help.full.options_header"))
    print("    -p, --path, --landas       " + _("opt.path"))
    print("    -o, --output, --labas      " + _("opt.output"))
    print("    -i, --ignore, --balewala   " + _("opt.ignore"))
    print("    -t, --title, --pamagat     " + _("opt.title"))
    print("    --no-gitignore, --huwag-gitignore   " + _("opt.no_gitignore"))
    print("    --include-output, --isama-output    " + _("opt.include_output"))
    print("    --lang, --wika             " + _("opt.lang"))
    print("    --verbose                  " + _("opt.verbose"))
    print("    -v, --version, --bersyon   " + _("opt.version"))
    print("    -h, --help, --tulong       " + _("opt.help"))
    print()
    print(_("help.full.examples_header"))
    print("    dirstructgen -p src/ -o docs/STRUCTURE.md")
    print("    dirstructgen --lang fil --landas src/")
    print("    dirstructgen --no-gitignore -o FULL_TREE.md")
    print()


def print_context_help(args) -> None:
    _header(_("ctx.title"))
    ignore = ", ".join(args.ignore) if args.ignore else _("label.none")
    gitignore = _("label.enabled") if not args.no_gitignore else _("label.disabled")
    include = _("label.yes") if args.include_output else _("label.no")

    print(_("ctx.flags_used"))
    print(f"    {_('label.path')}: {args.path}")
    print(f"    {_('label.output')}: {args.output}")
    print(f"    {_('label.ignore')}: {ignore}")
    print(f"    {_('label.title')}: {args.title or _('default.title')}")
    print(f"    {_('label.gitignore')}: {gitignore}")
    print(f"    {_('label.include_output')}: {include}")
    print()


def print_version() -> None:
    print()
    print("=" * 33)
    print("           DirStructGen")
    print("   Directory Structure Generator")
    print("=" * 33)
    print()
    print(f"VERSION :  {__version__}")
    print("Python  :  3.11+")
    print("License :  MIT")
    print()


_OPTION_HELP: dict[str, tuple[str, str]] = {
    "path": ("-p, --path, --landas", "opt.path"),
    "landas": ("-p, --path, --landas", "opt.path"),
    "output": ("-o, --output, --labas", "opt.output"),
    "labas": ("-o, --output, --labas", "opt.output"),
    "ignore": ("-i, --ignore, --balewala", "opt.ignore"),
    "balewala": ("-i, --ignore, --balewala", "opt.ignore"),
    "title": ("-t, --title, --pamagat", "opt.title"),
    "pamagat": ("-t, --title, --pamagat", "opt.title"),
    "lang": ("--lang, --wika", "opt.lang"),
    "wika": ("--lang, --wika", "opt.lang"),
    "version": ("-v, --version, --bersyon", "opt.version"),
    "bersyon": ("-v, --version, --bersyon", "opt.version"),
    "help": ("-h, --help, --tulong", "opt.help"),
    "tulong": ("-h, --help, --tulong", "opt.help"),
}


def print_option_help(name: str) -> None:
    key = name.lower().lstrip("-")
    entry = _OPTION_HELP.get(key)
    if not entry:
        print(_("error.unknown_option", option=name))
        return
    flags, help_key = entry
    _header(flags)
    print(f"  {_(help_key)}")
    print()
