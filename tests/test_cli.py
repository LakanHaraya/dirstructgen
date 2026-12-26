"""
tests/test_cli.py
Tests para sa CLI behavior — Filipino-first flags.
"""

import pytest

from sangaylikha.cli import _build_parser, _handle_help

# ---------- Bagong Filipino short flags ----------


def test_short_landas():
    args = _build_parser().parse_args(["-l", "src/"])
    assert args.path == "src/"


def test_short_resulta():
    args = _build_parser().parse_args(["-r", "out.md"])
    assert args.output == "out.md"


def test_short_balewala():
    args = _build_parser().parse_args(["-w", "build", "dist"])
    assert args.ignore == ["build", "dist"]


def test_short_pamagat():
    args = _build_parser().parse_args(["-p", "Aking Proyekto"])
    assert args.title == "Aking Proyekto"


def test_short_wika():
    args = _build_parser().parse_args(["-k", "en"])
    assert args.lang == "en"


def test_short_bersiyon():
    args = _build_parser().parse_args(["-v"])
    assert args.version is True


def test_short_tulong_parser():
    args = _build_parser().parse_args(["-t"])
    assert args.help is True


# ---------- English long flags (compatibility) ----------


def test_english_long_path_output():
    args = _build_parser().parse_args(["--path", "src/", "--output", "out.md"])
    assert args.path == "src/"
    assert args.output == "out.md"


def test_english_long_title_help():
    args = _build_parser().parse_args(["--title", "X", "--help"])
    assert args.title == "X"
    assert args.help is True


# ---------- Breaking changes: old short flags ----------


def test_p_is_now_pamagat_not_path():
    """-p ay pamagat na, hindi path."""
    args = _build_parser().parse_args(["-p", "X"])
    assert args.title == "X"
    assert args.path == "."  # default pa rin


def test_old_o_removed():
    """-o ay tinanggal na (dating --output)."""
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["-o", "out.md"])


def test_old_i_was_ignore_now_isama():
    """Sa v0.3.0, -i ay tinanggal (dating --ignore).

    Sa v0.6.0, -i ay ibinalik bilang --isama (bagong kahulugan:
    force-include). Ito ay hindi backward compat sa dating -i.
    """
    args = _build_parser().parse_args(["-i", "foo"])
    assert args.include == ["foo"]


# ---------- _handle_help ----------


def test_handle_help_all_forms():
    assert _handle_help(["-t"]) is True
    assert _handle_help(["-h"]) is True
    assert _handle_help(["--tulong"]) is True
    assert _handle_help(["--help"]) is True


def test_handle_help_with_topic():
    assert _handle_help(["--tulong", "landas"]) is True
    assert _handle_help(["-t", "path"]) is True


def test_handle_help_no_help_flag():
    assert _handle_help(["-l", "src/"]) is False
    assert _handle_help([]) is False


# ---------- _configure_language default (Filipino-first) ----------


def test_configure_language_default_fil(monkeypatch):
    """Walang flag, walang LNDH_LANG → Filipino (Filipino-first default)."""
    from sangaylikha import i18n, locales  # noqa: F401
    from sangaylikha.cli import _configure_language

    monkeypatch.delenv("LNDH_LANG", raising=False)
    _configure_language([])
    assert i18n.get_language() == "fil"


def test_configure_language_default_fil_even_with_system_lang(monkeypatch):
    """LANG=en_US ay hindi makakaapekto — Filipino pa rin default."""
    from sangaylikha import i18n, locales  # noqa: F401
    from sangaylikha.cli import _configure_language

    monkeypatch.delenv("LNDH_LANG", raising=False)
    monkeypatch.setenv("LANG", "en_US.UTF-8")

    _configure_language([])
    assert i18n.get_language() == "fil"


def test_configure_language_explicit_en(monkeypatch):
    """-k en → English, kahit Filipino-first."""
    from sangaylikha import i18n, locales  # noqa: F401
    from sangaylikha.cli import _configure_language

    for var in ("LNDH_LANG", "LANGUAGE", "LC_ALL", "LC_MESSAGES", "LANG"):
        monkeypatch.delenv(var, raising=False)

    _configure_language(["-k", "en"])
    assert i18n.get_language() == "en"


def test_configure_language_invalid_falls_back_to_fil(monkeypatch):
    """Invalid language code → fallback sa Filipino (Filipino-first)."""
    from sangaylikha import i18n, locales  # noqa: F401
    from sangaylikha.cli import _configure_language

    for var in ("LNDH_LANG", "LANGUAGE", "LC_ALL", "LC_MESSAGES", "LANG"):
        monkeypatch.delenv(var, raising=False)

    _configure_language(["-k", "xyz"])
    assert i18n.get_language() == "fil"


# ---------- idinagdag sa v0.5.0 ----------


def test_pati_resulta():
    """Ang --pati-resulta ay para sa include_output."""
    args = _build_parser().parse_args(["--pati-resulta"])
    assert args.include_output is True


def test_with_output():
    """Ang --with-output ay English alias para sa --pati-resulta."""
    args = _build_parser().parse_args(["--with-output"])
    assert args.include_output is True


def test_old_isama_resulta_removed():
    """Ang --isama-resulta ay tinanggal na sa v0.6.2."""
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["--isama-resulta"])


def test_old_include_output_removed():
    """Ang --include-output ay tinanggal na sa v0.6.2."""
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["--include-output"])


def test_include_alias():
    """Ang --include ay English alias para sa --isama."""
    args = _build_parser().parse_args(["--include", "foo"])
    assert args.include == ["foo"]


def test_masalita():
    """Ang --masalita ay para sa verbose."""
    args = _build_parser().parse_args(["--masalita"])
    assert args.verbose is True


def test_old_labas_removed():
    """Ang --labas at -b ay tinanggal na sa v0.5.0."""
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["--labas", "out.md"])
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["-b", "out.md"])


def test_old_isama_output_removed():
    """Ang --isama-output ay tinanggal na sa v0.5.0."""
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["--isama-output"])


def test_english_alias_verbose_still_works():
    """Ang --verbose (English alias) ay gumagana pa rin."""
    args = _build_parser().parse_args(["--verbose"])
    assert args.verbose is True


# ---------- v0.6.0: -i/--isama force-include ----------


def test_short_isama():
    """Ang -i ay para sa --isama (force-include)."""
    args = _build_parser().parse_args(["-i", ".vscode"])
    assert args.include == [".vscode"]


def test_isama_multiple():
    """-i .pio .vscode — multiple force-include patterns."""
    args = _build_parser().parse_args(["-i", ".pio", ".vscode"])
    assert args.include == [".pio", ".vscode"]


def test_isama_and_w_together():
    """-i .vscode -w "*.log" — pareho gumagana (different dest)."""
    args = _build_parser().parse_args(["-i", ".vscode", "-w", "*.log"])
    assert args.include == [".vscode"]
    assert args.ignore == ["*.log"]
