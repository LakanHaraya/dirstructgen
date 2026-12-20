"""
tests/test_cli.py
Tests para sa CLI behavior — Filipino-first flags.
"""

import pytest

from dirstructgen.cli import _build_parser, _handle_help

# ---------- Bagong Filipino short flags ----------


def test_short_landas():
    args = _build_parser().parse_args(["-l", "src/"])
    assert args.path == "src/"


def test_short_labas():
    args = _build_parser().parse_args(["-b", "out.md"])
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


def test_short_bersyon():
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


def test_old_o_i_removed():
    """-o at -i ay tinanggal na (dating output/ignore)."""
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["-o", "out.md"])
    with pytest.raises(SystemExit):
        _build_parser().parse_args(["-i", "foo"])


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
