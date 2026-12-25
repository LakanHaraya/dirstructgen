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


def _syntax_block() -> None:
    print(_("help.syntax.header"))
    print(f"    sangaylikha [{_('syntax.options')}]...")
    print(f"    sangaylikha {{? | (-t | -h | --tulong) [{_('syntax.topic')}]}}")
    print()
    print(_("help.syntax.notation"))
    print()


def print_quick_help() -> None:
    _header(_("help.quick.title"))
    print(f"  {_('help.quick.subtitle')}\n")
    _syntax_block()
    print(_("help.quick.usage_header"))
    print("    sangaylikha")
    print("    sangaylikha -l src/")
    print("    sangaylikha -r docs/ESTRUKTURA.md")
    print("    sangaylikha -k fil -l src/")
    print()
    print(_("help.quick.flags_header"))
    _flag_line("-l, --landas <DIR>", _("opt.path"))
    _flag_line("-r, --resulta <FILE>", _("opt.output"))
    _flag_line("-w, --balewala <PAT>...", _("opt.ignore"))
    _flag_line("-i, --isama <PAT>...", _("opt.include"))
    _flag_line("-p, --pamagat <TEXT>", _("opt.title"))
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
    _syntax_block()
    print(_("help.full.options_header"))
    _flag_line("-l, --landas <DIR>", _("opt.path"))
    _flag_line("-r, --resulta <FILE>", _("opt.output"))
    _flag_line("-w, --balewala <PAT>...", _("opt.ignore"))
    _flag_line("-i, --isama <PAT>...", _("opt.include"))
    _flag_line("-p, --pamagat <TEXT>", _("opt.title"))
    _flag_line("--huwag-gitignore", _("opt.no_gitignore"))
    _flag_line("--isama-resulta", _("opt.include_output"))
    _flag_line("-k, --wika <auto|fil|en>", _("opt.lang"))
    _flag_line("--masalita", _("opt.verbose"))
    _flag_line("-v, --bersiyon", _("opt.version"))
    _flag_line("-t, -h, --tulong [PAKSA]", _("opt.help"))
    print()
    print(_("help.full.examples_header"))
    print("    sangaylikha -l src/ -r docs/ESTRUKTURA.md")
    print("    sangaylikha -k fil -l src/")
    print("    sangaylikha --huwag-gitignore -r FULL_TREE.md")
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
    "landas": ("-l, --landas <DIR>", "opt.path"),
    "path": ("-l, --landas <DIR>", "opt.path"),
    "resulta": ("-r, --resulta <FILE>", "opt.output"),
    "output": ("-r, --resulta <FILE>", "opt.output"),
    "balewala": ("-w, --balewala <PAT>...", "opt.ignore"),
    "ignore": ("-w, --balewala <PAT>...", "opt.ignore"),
    "isama": ("-i, --isama <PAT>...", "opt.include"),
    "pamagat": ("-p, --pamagat <TEXT>", "opt.title"),
    "title": ("-p, --pamagat <TEXT>", "opt.title"),
    "wika": ("-k, --wika <auto|fil|en>", "opt.lang"),
    "lang": ("-k, --wika <auto|fil|en>", "opt.lang"),
    "bersiyon": ("-v, --bersiyon", "opt.version"),
    "version": ("-v, --bersiyon", "opt.version"),
    "tulong": ("-t, -h, --tulong [PAKSA]", "opt.help"),
    "help": ("-t, -h, --tulong [PAKSA]", "opt.help"),
    "masalita": ("--masalita", "opt.verbose"),
    "verbose": ("--masalita", "opt.verbose"),
    "isama-resulta": ("--isama-resulta", "opt.include_output"),
    "include-output": ("--isama-resulta", "opt.include_output"),
    "huwag-gitignore": ("--huwag-gitignore", "opt.no_gitignore"),
    "no-gitignore": ("--huwag-gitignore", "opt.no_gitignore"),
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
