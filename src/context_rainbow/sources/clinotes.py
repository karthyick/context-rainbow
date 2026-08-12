"""Optional read-only adapter for a repository's `.clinotes` memory."""

from __future__ import annotations

from pathlib import Path

from ..models import OkfDocument


def load_clinotes(root: str | Path) -> tuple[OkfDocument, ...]:
    """Load Clinotes index/detail files when a project opts in.

    This adapter uses only the filesystem and does not import Clinotes, keeping
    the core package dependency-free. Details are exposed as documents for a
    higher-level router to select; no source code is embedded.
    """
    clinotes = Path(root) / ".clinotes"
    index = clinotes / "INDEX.md"
    if not index.is_file():
        return ()
    documents: list[OkfDocument] = []
    for detail in sorted((clinotes / "detail").glob("*.md")) if (clinotes / "detail").is_dir() else ():
        memory_id = detail.stem
        text = detail.read_text(encoding="utf-8")
        title = next(
            (
                line.split(":", 1)[1].strip()
                for line in text.splitlines()
                if line.startswith("title:")
            ),
            memory_id,
        )
        documents.append(OkfDocument(id=f"clinotes:{memory_id}", type="project-memory", title=title, body=text, metadata={"source": "clinotes"}))
    return tuple(documents)
