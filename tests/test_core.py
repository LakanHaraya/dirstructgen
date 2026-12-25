"""
tests/test_core.py
Smoke tests para sa sangaylikha.
"""

from sangaylikha.core import generate_tree, save_markdown
from sangaylikha.ignore import DEFAULT_IGNORE, should_ignore


def test_should_ignore_exact():
    assert should_ignore("node_modules", {"node_modules"})
    assert not should_ignore("src", {"node_modules"})


def test_should_ignore_glob():
    assert should_ignore("a.pyc", {"*.pyc"})
    assert not should_ignore("a.py", {"*.pyc"})


def test_default_ignore_contains_pio():
    assert ".pio" in DEFAULT_IGNORE
    assert ".git" in DEFAULT_IGNORE


def test_generate_tree_simple(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "main.cpp").write_text("")
    (tmp_path / "README.md").write_text("")

    tree = generate_tree(str(tmp_path), DEFAULT_IGNORE)
    text = "\n".join(tree)
    assert "README.md" in text
    assert "src/" in text or "src" in text
    assert "main.cpp" in text


def test_generate_tree_ignores_matches(tmp_path):
    (tmp_path / "keep.txt").write_text("")
    (tmp_path / "drop.pyc").write_text("")
    (tmp_path / "node_modules").mkdir()

    tree = generate_tree(str(tmp_path), DEFAULT_IGNORE)
    text = "\n".join(tree)
    assert "keep.txt" in text
    assert "drop.pyc" not in text
    assert "node_modules" not in text


def test_include_name_forces_visibility(tmp_path):
    (tmp_path / "TREE.md").write_text("")
    patterns = DEFAULT_IGNORE | {"*.md"}
    tree = generate_tree(str(tmp_path), patterns, include_name="TREE.md")
    assert "TREE.md" in "\n".join(tree)


def test_save_markdown_creates_file(tmp_path):
    out = tmp_path / "out" / "TREE.md"
    save_markdown(["root/", "└── file.txt"], str(out), "Test")
    content = out.read_text(encoding="utf-8")
    assert "# Test" in content
    assert "```text" in content
    assert "file.txt" in content


def test_load_gitignore_skips_comments_and_blank(tmp_path):
    from sangaylikha.ignore import load_gitignore

    gi = tmp_path / ".gitignore"
    gi.write_text("# comment\n\nnode_modules\n*.log\n", encoding="utf-8")
    patterns = load_gitignore(str(tmp_path))
    assert "node_modules" in patterns
    assert "*.log" in patterns
    assert "# comment" not in patterns


def test_i18n_switch_language():
    from sangaylikha import i18n, locales  # noqa: F401

    i18n.set_language("en")
    assert "Created" in i18n._("success.created", path="x")
    i18n.set_language("fil")
    assert "Nalikha" in i18n._("success.created", path="x")


def test_detect_language_default_is_fil(monkeypatch):
    """Walang LNDH_LANG → Filipino (Filipino-first default)."""
    from sangaylikha import i18n, locales  # noqa: F401

    monkeypatch.delenv("LNDH_LANG", raising=False)
    assert i18n.detect_language() == "fil"


def test_detect_language_lndh_lang_override(monkeypatch):
    """LNDH_LANG=en → English (explicit override)."""
    from sangaylikha import i18n, locales  # noqa: F401

    monkeypatch.setenv("LNDH_LANG", "en")
    assert i18n.detect_language() == "en"


def test_detect_language_ignores_system_lang(monkeypatch):
    """System locale vars ay hindi nakakaapekto — LNDH_LANG lang ang override."""
    from sangaylikha import i18n, locales  # noqa: F401

    monkeypatch.delenv("LNDH_LANG", raising=False)
    monkeypatch.setenv("LANG", "en_US.UTF-8")
    monkeypatch.setenv("LC_ALL", "en_US.UTF-8")
    monkeypatch.setenv("LC_MESSAGES", "en_US")
    monkeypatch.setenv("LANGUAGE", "en")
    assert i18n.detect_language() == "fil"


# ---------- v0.6.0: path-based ignore ----------


def test_should_ignore_path_basic():
    """-w "src/file.txt" — path-based match (v0.6.0)."""
    assert should_ignore("file.txt", {"src/file.txt"}, "src/file.txt")
    assert not should_ignore("file.txt", {"src/file.txt"}, "other/file.txt")


def test_should_ignore_path_glob():
    """-w "src/*.log" — single-level glob (* does not cross /)."""
    assert should_ignore("app.log", {"src/*.log"}, "src/app.log")
    assert not should_ignore("app.log", {"src/*.log"}, "src/sub/app.log")


def test_should_ignore_root_only():
    """-w "/file.txt" — root-only match (leading slash)."""
    assert should_ignore("file.txt", {"/file.txt"}, "file.txt")
    assert not should_ignore("file.txt", {"/file.txt"}, "sub/file.txt")


def test_should_ignore_basename_still_works():
    """Backward compat: -w "file.txt" — basename match (anywhere)."""
    assert should_ignore("file.txt", {"file.txt"}, "any/depth/file.txt")
    assert should_ignore("file.txt", {"file.txt"}, "file.txt")


def test_should_ignore_backslash_normalized():
    """Windows pattern: -w "src\\file.txt" = -w "src/file.txt"."""
    assert should_ignore("file.txt", {"src\\file.txt"}, "src/file.txt")


# ---------- v0.6.0: --isama force-include ----------


def test_force_include_overrides_default(tmp_path):
    """--isama .vscode — show kahit nasa DEFAULT_IGNORE."""
    (tmp_path / ".vscode").mkdir()
    (tmp_path / ".vscode" / "settings.json").write_text("")
    (tmp_path / "README.md").write_text("")

    tree = generate_tree(
        str(tmp_path),
        DEFAULT_IGNORE,
        include_patterns={".vscode"},
    )
    text = "\n".join(tree)
    assert ".vscode" in text
    assert "settings.json" in text


def test_force_include_overrides_gitignore(tmp_path):
    """--isama build — show kahit nasa .gitignore."""
    (tmp_path / "build").mkdir()
    (tmp_path / "build" / "output.txt").write_text("")

    patterns = DEFAULT_IGNORE | {"build"}
    tree = generate_tree(
        str(tmp_path),
        patterns,
        include_patterns={"build"},
    )
    text = "\n".join(tree)
    assert "build" in text
    assert "output.txt" in text


def test_force_include_overrides_w(tmp_path):
    """--isama foo.txt -w foo.txt — --isama wins."""
    (tmp_path / "foo.txt").write_text("")

    tree = generate_tree(
        str(tmp_path),
        {"foo.txt"},
        include_patterns={"foo.txt"},
    )
    assert "foo.txt" in "\n".join(tree)


def test_force_include_path(tmp_path):
    """--isama "src/lib" — path-based include."""
    (tmp_path / "src" / "lib").mkdir(parents=True)
    (tmp_path / "src" / "lib" / "KTR.h").write_text("")
    (tmp_path / "src" / "other").mkdir()
    (tmp_path / "src" / "other" / "X.h").write_text("")

    tree = generate_tree(
        str(tmp_path),
        {"lib"},
        include_patterns={"src/lib"},
    )
    text = "\n".join(tree)
    assert "KTR.h" in text
    assert "X.h" in text


def test_force_include_basename(tmp_path):
    """--isama "*.md" — force-include all .md files."""
    (tmp_path / "a.md").write_text("")
    (tmp_path / "b.md").write_text("")
    (tmp_path / "c.txt").write_text("")

    tree = generate_tree(
        str(tmp_path),
        {"*.md"},
        include_patterns={"*.md"},
    )
    text = "\n".join(tree)
    assert "a.md" in text
    assert "b.md" in text
    assert "c.txt" in text
