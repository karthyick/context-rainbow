"""Core OKF document models."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class OkfDocument:
    """A parsed OKF document with its existing metadata preserved."""

    id: str
    type: str
    title: str
    color: str | None = None
    tags: tuple[str, ...] = ()
    relationships: tuple[dict[str, str], ...] = ()
    body: str = ""
    metadata: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class RoutedDocument:
    """A document selected for a task, with the match explanation."""

    document: OkfDocument
    reasons: tuple[str, ...]
    source: str = "okf"
