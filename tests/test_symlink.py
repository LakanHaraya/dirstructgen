"""
tests/test_symlink.py
Tests para sa symlink handling — iwas infinite loop.
"""

import pytest

from dirstructgen.core import generate_tree


def _try_symlink(target, link, target_is_directory=False):
    """Helper — skip test kung hindi supported ang symlink sa platform."""
    try:
        link.symlink_to(target, target_is_directory=target_is_directory)
    except (OSError, NotImplementedError) as e:
        pytest.skip(f"Cannot create symlink (privileged platform): {e}")


def test_symlink_shown_not_followed(tmp_path):
    """Symlink ay dapat lumitaw sa tree pero HINDI sundan ang mga nilalaman."""
    # Target directory SA LABAS ng scanned tree
    external = tmp_path / "external"
    external.mkdir()
    (external / "inside.txt").write_text("")

    # Scanned root — walang laman maliban sa symlink
    scan = tmp_path / "scan"
    scan.mkdir()

    link = scan / "link_to_target"
    _try_symlink(external, link, target_is_directory=True)

    tree = generate_tree(str(scan), set())
    text = "\n".join(tree)

    # Symlink entry lumalabas kasama arrow marker
    assert "link_to_target ->" in text
    # Pero HINDI sinusundan — walang inside.txt na lalabas
    assert "inside.txt" not in text


def test_symlink_loop_does_not_hang(tmp_path):
    """Circular symlink (A/back_ref -> A) ay hindi dapat mag-hang."""
    a = tmp_path / "A"
    a.mkdir()
    (a / "file.txt").write_text("")

    # "back_ref" ang pangalan (hindi "loop") para hindi mag-conflict
    # sa "loop" sa pytest temp folder name
    link = a / "back_ref"
    _try_symlink(a, link, target_is_directory=True)

    tree = generate_tree(str(tmp_path), set())
    text = "\n".join(tree)

    # Symlink lumalabas ISANG BESES lang (walang recursive expansion)
    assert text.count("back_ref ->") == 1
    # file.txt lumalabas ISANG BESES lang (under A, hindi recursive sa back_ref)
    assert text.count("file.txt") == 1


def test_regular_dir_still_followed(tmp_path):
    """Regular na subdirectory ay dapat pa ring sundan (walang regression)."""
    sub = tmp_path / "sub"
    sub.mkdir()
    (sub / "file.txt").write_text("")

    tree = generate_tree(str(tmp_path), set())
    text = "\n".join(tree)

    assert "sub" in text
    assert "file.txt" in text
