"""Context Rainbow color rules."""

from __future__ import annotations

from collections.abc import Iterable

DEFAULT_COLORS = frozenset({"blue", "green", "amber", "red", "violet", "cyan", "pink", "orange"})


class ColorValidationError(ValueError):
    """Raised when color metadata violates the Rainbow contract."""


def validate_color(color: str | None, allowed: Iterable[str] = DEFAULT_COLORS) -> None:
    """Validate one optional color value."""
    if color is not None and color not in set(allowed):
        raise ColorValidationError(f"unsupported color {color!r}")


def validate_sibling_colors(children: Iterable[object]) -> None:
    """Ensure direct children of a splitter do not share a color.

    Objects must expose ``id`` and optional ``color`` attributes. Uncolored
    children are allowed, but a color cannot be reused by two siblings.
    """
    seen: dict[str, str] = {}
    for child in children:
        color = getattr(child, "color", None)
        child_id = str(getattr(child, "id", "<unknown>"))
        if color is None:
            raise ColorValidationError(f"sibling {child_id!r} is missing a color")
        validate_color(color)
        previous = seen.get(color)
        if previous is not None:
            raise ColorValidationError(
                f"siblings {previous!r} and {child_id!r} share color {color!r}"
            )
        seen[color] = child_id
