from context_rainbow.sources.clinotes import load_clinotes


def test_clinotes_is_optional(tmp_path) -> None:
    assert load_clinotes(tmp_path) == ()


def test_clinotes_details_are_exposed_as_project_memory(tmp_path) -> None:
    detail = tmp_path / ".clinotes" / "detail"
    detail.mkdir(parents=True)
    (tmp_path / ".clinotes" / "INDEX.md").write_text("# index\n", encoding="utf-8")
    (detail / "d1.md").write_text("title: Use refresh tokens\n\nWhy...", encoding="utf-8")

    loaded = load_clinotes(tmp_path)
    assert loaded[0].id == "clinotes:d1"
    assert loaded[0].title == "Use refresh tokens"
    assert loaded[0].metadata["source"] == "clinotes"
