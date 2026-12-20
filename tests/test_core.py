"""
tests/test_core.py
Smoke tests para sa dirstructgen.
"""

from dirstructgen.core import generate_tree, save_markdown
from dirstructgen.ignore import DEFAULT_IGNORE, should_ignore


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
    from dirstructgen.ignore import load_gitignore

    gi = tmp_path / ".gitignore"
    gi.write_text("# comment\n\nnode_modules\n*.log\n", encoding="utf-8")
    patterns = load_gitignore(str(tmp_path))
    assert "node_modules" in patterns
    assert "*.log" in patterns
    assert "# comment" not in patterns


def test_i18n_switch_language():
    from dirstructgen import i18n, locales  # noqa: F401

    i18n.set_language("en")
    assert "Created" in i18n._("success.created", path="x")
    i18n.set_language("fil")
    assert "Nalikha" in i18n._("success.created", path="x")


def test_detect_language_default_is_fil(monkeypatch):
    """Walang LNDH_LANG → Filipino (Filipino-first default)."""
    from dirstructgen import i18n, locales  # noqa: F401

    monkeypatch.delenv("LNDH_LANG", raising=False)
    assert i18n.detect_language() == "fil"


def test_detect_language_lndh_lang_override(monkeypatch):
    """LNDH_LANG=en → English (explicit override)."""
    from dirstructgen import i18n, locales  # noqa: F401

    monkeypatch.setenv("LNDH_LANG", "en")
    assert i18n.detect_language() == "en"


def test_detect_language_ignores_system_lang(monkeypatch):
    """System locale vars ay hindi nakakaapekto — LNDH_LANG lang ang override."""
    from dirstructgen import i18n, locales  # noqa: F401

    monkeypatch.delenv("LNDH_LANG", raising=False)
    monkeypatch.setenv("LANG", "en_US.UTF-8")
    monkeypatch.setenv("LC_ALL", "en_US.UTF-8")
    monkeypatch.setenv("LC_MESSAGES", "en_US")
    monkeypatch.setenv("LANGUAGE", "en")
    assert i18n.detect_language() == "fil"
