from dataclasses import dataclass

import pytest

from context_rainbow import ColorValidationError, validate_sibling_colors


@dataclass
class Node:
    id: str
    color: str | None


def test_sibling_colors_must_be_unique() -> None:
    with pytest.raises(ColorValidationError, match="share color 'blue'"):
        validate_sibling_colors([Node("a", "blue"), Node("b", "blue")])


def test_colors_can_repeat_in_different_branches() -> None:
    validate_sibling_colors([Node("a", "blue"), Node("b", "amber")])
    validate_sibling_colors([Node("nested-a", "blue")])


def test_unknown_color_is_rejected() -> None:
    with pytest.raises(ColorValidationError, match="unsupported color"):
        validate_sibling_colors([Node("a", "magenta")])


def test_missing_color_is_rejected() -> None:
    with pytest.raises(ColorValidationError, match="missing a color"):
        validate_sibling_colors([Node("a", "blue"), Node("b", None)])
