"""
tests/test_help.py
Tests para sa help output format (v0.6.1 minimal GNU-style).
"""

from sangaylikha.help import print_full_help, print_quick_help, print_version
from sangaylikha.version import __version__


def test_print_version_1_line(capsys):
    """Version output — 1 line, GNU convention."""
    print_version()
    captured = capsys.readouterr()
    assert captured.out == f"sangaylikha {__version__}\n"


def test_quick_help_no_banner(capsys):
    """Quick help — walang decorative banners, may Paggamit: line."""
    from sangaylikha import i18n, locales  # noqa: F401

    i18n.set_language("fil")
    print_quick_help()
    captured = capsys.readouterr()
    assert "====" not in captured.out
    assert "----" not in captured.out
    assert "Paggamit:" in captured.out
    assert "PANGUNAHING PAGGAMIT" in captured.out
    assert "KARANIWANG SAGISAG" in captured.out


def test_full_help_has_sections(capsys):
    """Full help — may expected sections, walang banners."""
    from sangaylikha import i18n, locales  # noqa: F401

    i18n.set_language("fil")
    print_full_help()
    captured = capsys.readouterr()
    assert "MGA OPSIYON" in captured.out
    assert "MGA HALIMBAWA" in captured.out
    assert "====" not in captured.out
