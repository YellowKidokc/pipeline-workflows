from pathlib import Path

from compact_digest import digest, name_key


def test_numbered_series_are_not_collapsed():
    assert name_key(Path("Paper 1.md")) != name_key(Path("Paper 2.md"))


def test_styled_render_can_share_name_key():
    assert name_key(Path("Master Equation.md")) == name_key(Path("Master Equation - Styled.html"))


def test_digest_exposes_lineage_declarations(tmp_path: Path):
    paper = tmp_path / "MASTER_EQUATION_v4.md"
    paper.write_text(
        "# Master Equation\n\nThis canonical version supersedes version 3.\n\n"
        "A substantial paragraph follows so the digest has ordinary content as well as lineage evidence.",
        encoding="utf-8",
    )
    result = digest(paper, tmp_path)
    assert result["lineage"]["declarations"]
    assert any("supersedes" in line for line in result["lineage"]["declarations"])
