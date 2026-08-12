from context_rainbow import ContextRainbow, OkfDocument


def test_router_matches_map_without_loading_unrelated_documents() -> None:
    selected = ContextRainbow(
        [
            OkfDocument("auth.refresh-token", "code-context", "Refresh token", color="red"),
            OkfDocument("billing", "index", "Billing", color="blue"),
        ]
    ).route("Fix refresh token expiry")

    assert [item.document.id for item in selected] == ["auth.refresh-token"]
    assert selected[0].document.color == "red"


def test_router_does_not_match_shorter_terms_inside_words() -> None:
    selected = ContextRainbow(
        [
            OkfDocument("auth", "Index", "Auth"),
            OkfDocument("authoring", "Index", "Authoring"),
        ]
    ).route("authoring")

    assert [item.document.id for item in selected] == ["authoring"]
