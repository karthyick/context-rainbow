"""Deterministic, lightweight OKF routing."""

from __future__ import annotations

import re
from collections.abc import Iterable

from .models import OkfDocument, RoutedDocument


class ContextRainbow:
    """Select OKF documents using task terms without loading their bodies."""

    def __init__(self, documents: Iterable[OkfDocument]) -> None:
        self.documents = tuple(documents)

    def route(self, prompt: str) -> tuple[RoutedDocument, ...]:
        """Return deterministically ordered documents matching ``prompt``.

        Matching uses document IDs, titles, tags, and existing relationship
        targets. The document body is never needed for routing.
        """
        prompt_lc = prompt.lower()
        routed: list[RoutedDocument] = []
        for document in self.documents:
            haystack = " ".join(
                [document.id, document.title, *document.tags, *(r.get("target", "") for r in document.relationships)]
            ).lower()
            terms = [term for term in re.findall(r"[a-z0-9][a-z0-9._/-]+", haystack) if len(term) > 2]
            hits = tuple(
                sorted(
                    {
                        term
                        for term in terms
                        if re.search(
                            r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])",
                            prompt_lc,
                        )
                    }
                )
            )
            if hits:
                routed.append(RoutedDocument(document, tuple(f"term:{term}" for term in hits)))
        return tuple(sorted(routed, key=lambda item: (-len(item.reasons), item.document.id)))
