"""
sangaylikha/help.py
Help display functions.
"""

from __future__ import annotations

from sangaylikha.i18n import _
from sangaylikha.version import __version__


def _header(title: str) -> None:
    print()
    print("=" * 52)
    print(f"  {title}")
    print("=" * 52)
    print()


def _flag_line(flags: str, desc: str) -> None:
    print(f"    {flags:<28} {desc}")


def print_quick_help() -> None:
    _header(_("help.quick.title"))
    print(f"  {_('help.quick.subtitle')}\n")
    print(_("help.quick.usage_header"))
    print("    sangaylikha")
    print("    sangaylikha -l src/")
    print("    sangaylikha -b docs/STRUKTURA.md")
    print("    sangaylikha -k fil -l src/")
    print()
    print(_("help.quick.flags_header"))
    _flag_line("-l, --landas", _("opt.path"))
    _flag_line("-b, --labas", _("opt.output"))
    _flag_line("-w, --balewala", _("opt.ignore"))
    _flag_line("-p, --pamagat", _("opt.title"))
    print()
    print(_("help.quick.more_header"))
    print("    sangaylikha --tulong")
    print("    sangaylikha --tulong landas")
    print("    sangaylikha --bersiyon")
    print()


def print_full_help() -> None:
    _header(_("help.full.title"))
    print(_("help.full.description"))
    print()
    print(_("help.full.options_header"))
    _flag_line("-l, --landas", _("opt.path"))
    _flag_line("-b, --labas", _("opt.output"))
    _flag_line("-w, --balewala", _("opt.ignore"))
    _flag_line("-p, --pamagat", _("opt.title"))
    _flag_line("--huwag-gitignore", _("opt.no_gitignore"))
    _flag_line("--isama-output", _("opt.include_output"))
    _flag_line("-k, --wika", _("opt.lang"))
    _flag_line("--verbose", _("opt.verbose"))
    _flag_line("-v, --bersiyon", _("opt.version"))
    _flag_line("-t, --tulong", _("opt.help"))
    print()
    print(_("help.full.examples_header"))
    print("    sangaylikha -l src/ -b docs/STRUKTURA.md")
    print("    sangaylikha -k fil -l src/")
    print("    sangaylikha --huwag-gitignore -b FULL_TREE.md")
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
    print("           Sangaylikha")
    print(f"   {_('app.tagline')}")
    print("=" * 33)
    print()
    print(f"{_('version.label')} :  {__version__}")
    print(f"{_('version.python')} :  3.11+")
    print(f"{_('version.license')} :  MIT")
    print()


_OPTION_HELP: dict[str, tuple[str, str]] = {
    "landas": ("-l, --landas", "opt.path"),
    "path": ("-l, --landas", "opt.path"),
    "labas": ("-b, --labas", "opt.output"),
    "output": ("-b, --labas", "opt.output"),
    "balewala": ("-w, --balewala", "opt.ignore"),
    "ignore": ("-w, --balewala", "opt.ignore"),
    "pamagat": ("-p, --pamagat", "opt.title"),
    "title": ("-p, --pamagat", "opt.title"),
    "wika": ("-k, --wika", "opt.lang"),
    "lang": ("-k, --wika", "opt.lang"),
    "bersiyon": ("-v, --bersiyon", "opt.version"),
    "version": ("-v, --bersiyon", "opt.version"),
    "tulong": ("-t, --tulong", "opt.help"),
    "help": ("-t, --tulong", "opt.help"),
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
