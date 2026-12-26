"""
sangaylikha/help.py
Help display functions.

Minimal GNU/POSIX-style output (v0.6.1):
- Walang decorative banners (====)
- Paggamit: line sa itaas (GNU convention)
- 2-space indent
- ALL CAPS section headers
- Aligned colons sa context help
"""

from __future__ import annotations

from sangaylikha.i18n import _, get_language
from sangaylikha.version import __version__


def _flag_line(flags: str, desc: str) -> None:
    print(f"  {flags:<28} {desc}")


def _usage_line() -> None:
    """Print Paggamit: line (GNU/POSIX convention)."""
    label = _("help.usage_label")
    opts = _("syntax.options")
    topic = _("syntax.topic")
    prefix = f"{label}: "
    indent = " " * len(prefix)
    print(f"{prefix}sangaylikha [{opts}]...")
    print(f"{indent}sangaylikha {{? | (-t | -h | --tulong) [{topic}]}}")
    print()


def _extract_usage(flags: str) -> list[str]:
    """Extract usage forms from flags string.

    Examples:
        '-l, --landas <DIR>' → ['-l <DIR>', '--landas <DIR>']
        '--huwag-gitignore' → ['--huwag-gitignore']
        '-t, -h, --tulong [PAKSA]' → ['-t [PAKSA]', '-h [PAKSA]', '--tulong [PAKSA]']
    """
    parts = [p.strip() for p in flags.split(",")]
    last = parts[-1]
    placeholder = ""
    for bracket in ("<", "["):
        idx = last.find(bracket)
        if idx != -1:
            placeholder = " " + last[idx:]
            last = last[:idx].strip()
            parts[-1] = last
            break
    return [p + placeholder for p in parts]


def print_quick_help() -> None:
    _usage_line()
    print(_("help.quick.usage_header"))
    print("  sangaylikha")
    print("  sangaylikha -l src/")
    print("  sangaylikha -r docs/ESTRUKTURA.md")
    print("  sangaylikha -k fil -l src/")
    print()
    print(_("help.quick.flags_header"))
    _flag_line("-l, --landas <DIR>", _("opt.path"))
    _flag_line("-r, --resulta <FILE>", _("opt.output"))
    _flag_line("-w, --balewala <PAT>...", _("opt.ignore"))
    _flag_line("-i, --isama <PAT>...", _("opt.include"))
    _flag_line("-p, --pamagat <TEXT>", _("opt.title"))
    print()
    print(_("help.quick.more_header"))
    print("  sangaylikha --tulong")
    print("  sangaylikha --tulong landas")
    print("  sangaylikha --bersiyon")
    print()


def print_full_help() -> None:
    _usage_line()
    print(_("help.full.description"))
    print()
    print(_("help.full.options_header"))
    _flag_line("-l, --landas <DIR>", _("opt.path"))
    _flag_line("-r, --resulta <FILE>", _("opt.output"))
    _flag_line("-w, --balewala <PAT>...", _("opt.ignore"))
    _flag_line("-i, --isama <PAT>...", _("opt.include"))
    _flag_line("-p, --pamagat <TEXT>", _("opt.title"))
    _flag_line("--huwag-gitignore", _("opt.no_gitignore"))
    _flag_line("--pati-resulta", _("opt.include_output"))
    _flag_line("-k, --wika <auto|fil|en>", _("opt.lang"))
    _flag_line("--masalita", _("opt.verbose"))
    _flag_line("-v, --bersiyon", _("opt.version"))
    _flag_line("-t, -h, --tulong [PAKSA]", _("opt.help"))
    print()
    print(_("help.full.examples_header"))
    print("  sangaylikha -l src/ -r docs/ESTRUKTURA.md")
    print("  sangaylikha -k fil -l src/")
    print("  sangaylikha --huwag-gitignore -r FULL_TREE.md")
    print()


def print_context_help(args) -> None:
    ignore = ", ".join(args.ignore) if args.ignore else _("label.none")
    gitignore = _("label.enabled") if not args.no_gitignore else _("label.disabled")
    include_output_value = _("label.yes") if args.include_output else _("label.no")
    include_value = ", ".join(args.include) if args.include else _("label.none")
    lang_value = get_language()

    print(_("ctx.flags_used"))
    print(f"  {'landas':<14}:  {args.path}")
    print(f"  {'resulta':<14}:  {args.output}")
    print(f"  {'balewala':<14}:  {ignore}")
    print(f"  {'isama':<14}:  {include_value}")
    print(f"  {'pamagat':<14}:  {args.title or _('default.title')}")
    print(f"  {'.gitignore':<14}:  {gitignore}")
    print(f"  {'pati-resulta':<14}:  {include_output_value}")
    print(f"  {'wika':<14}:  {lang_value}")
    print()


def print_version() -> None:
    """1-line version output (GNU convention)."""
    print(f"sangaylikha {__version__}")


_OPTION_HELP: dict[str, tuple[str, str]] = {
    "landas": ("-l, --landas <DIR>", "opt.path"),
    "path": ("-l, --landas <DIR>", "opt.path"),
    "resulta": ("-r, --resulta <FILE>", "opt.output"),
    "output": ("-r, --resulta <FILE>", "opt.output"),
    "balewala": ("-w, --balewala <PAT>...", "opt.ignore"),
    "ignore": ("-w, --balewala <PAT>...", "opt.ignore"),
    "isama": ("-i, --isama <PAT>...", "opt.include"),
    "include": ("-i, --isama <PAT>...", "opt.include"),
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
    "pati-resulta": ("--pati-resulta", "opt.include_output"),
    "with-output": ("--pati-resulta", "opt.include_output"),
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
    usages = _extract_usage(flags)
    label = _("help.usage_label")
    prefix = f"{label}: "
    indent = " " * len(prefix)
    print(f"{prefix}sangaylikha {usages[0]}")
    for u in usages[1:]:
        print(f"{indent}sangaylikha {u}")
    print()
    print(f"  {_(help_key)}")
    print()
