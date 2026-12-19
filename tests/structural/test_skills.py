"""Tests for skill structure."""

from pathlib import Path

import pytest

from helpers import parse_frontmatter


SKILLS_DIR = Path(__file__).resolve().parent.parent.parent / "skills"
SKILL_DIRS = sorted(
    d for d in SKILLS_DIR.iterdir()
    if d.is_dir() and (d / "SKILL.md").exists()
) if SKILLS_DIR.is_dir() else []


def test_skill_count(skills_dir):
    """Total skill count matches expected value."""
    if not skills_dir.is_dir():
        assert 1 == 0
        return
    dirs = sorted(
        d for d in skills_dir.iterdir()
        if d.is_dir() and (d / "SKILL.md").exists()
    )
    assert len(dirs) == 3, (
        f"Expected 3 skills (aleph-memory + synthesize/tidy shims), found {len(dirs)}: {[d.name for d in dirs]}"
    )


@pytest.mark.parametrize("skill_dir", SKILL_DIRS, ids=lambda p: p.name)
def test_skill_has_frontmatter(skill_dir):
    """Each SKILL.md has valid YAML frontmatter with 'name' and 'description'."""
    fm, _ = parse_frontmatter(skill_dir / "SKILL.md")
    assert fm is not None, f"{skill_dir.name}/SKILL.md has no frontmatter"
    assert fm.get("name"), f"{skill_dir.name}/SKILL.md frontmatter missing 'name'"
    assert fm.get("description"), (
        f"{skill_dir.name}/SKILL.md frontmatter missing 'description'"
    )


def test_aleph_memory_and_shims_contract(skills_dir):
    """aleph-memory stays within budget, documents live-state safely, and legacy skills redirect cleanly."""
    import re

    am = skills_dir / "aleph-memory"
    full = am / "SKILL.md"
    compact = am / "SKILL-compact.md"
    modes = am / "references" / "modes.md"
    assert full.is_file() and compact.is_file() and modes.is_file()
    full_text = full.read_text(encoding="utf-8")
    compact_text = compact.read_text(encoding="utf-8")
    assert len(full_text.encode("utf-8")) <= 5120
    assert len(compact_text.encode("utf-8")) <= 2048
    for token in ("synthesize", "tidy", "live-state", "recall", "uv run --project", "clavain:engineering-docs"):
        assert token in full_text, f"aleph-memory missing {token!r}"
    assert "uv run --project" in compact_text
    for p in (full, compact, modes):
        text = p.read_text(encoding="utf-8")
        assert not re.search(r"/(?:home|Users|root)/[A-Za-z0-9._-]+/", text)
        assert "intersense" not in text.lower()
        assert "qmd:vsearch" not in text
        for target in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            assert (p.parent / target).resolve().is_file(), f"Broken link in {p.name}: {target}"

    for shim in ("synthesize", "tidy"):
        stext = (skills_dir / shim / "SKILL.md").read_text(encoding="utf-8")
        assert len(stext.encode("utf-8")) <= 2048
        assert "intermem:aleph-memory" in stext
        assert "deprecated" in stext.lower()
        assert "uv run --project" in stext
