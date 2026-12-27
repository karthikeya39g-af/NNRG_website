"""
app/storage/json_writer.py

Save extracted webpages as structured JSON.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


class JSONWriter:
    """
    Save extracted pages into JSON files.

    Directory structure:

    app/data/knowledge/
        page_0001.json
        page_0002.json
        ...
    """

    def __init__(self, output_dir: str | Path = "app/data/knowledge", clean: bool = False):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        if clean:
            self.reset()
        self.counter = self._next_index()

    def reset(self) -> int:
        """Remove existing page_*.json files so a fresh build has no stale data."""
        removed = 0
        for file in self.output_dir.glob("page_*.json"):
            file.unlink(missing_ok=True)
            removed += 1
        self.counter = 1
        return removed

    def _next_index(self) -> int:
        """Continue numbering if files already exist."""
        files = list(self.output_dir.glob("page_*.json"))
        if not files:
            return 1

        indexes = []
        for file in files:
            try:
                indexes.append(int(file.stem.split("_")[1]))
            except Exception:
                pass
        return max(indexes, default=0) + 1

    def _checksum(self, text: str) -> str:
        """SHA256 checksum for duplicate detection."""
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def save(self, page: dict) -> Path:
        """Save one extracted page to JSON."""
        data = {
            "id": self.counter,
            "url": page["url"],
            "title": page["title"],
            "headings": page.get("headings", []),
            "content": page.get("content", ""),
            "images": page.get("images", []),
            "tables": page.get("tables", []),
            "documents": page.get("documents", []),
            "contact_info": page.get("contact_info", {}),
            "meta": page.get("meta", {}),
            "links": page.get("links", []),
            "metadata": page.get("metadata", {}),
            "checksum": self._checksum(page.get("content", "")),
            "saved_at": datetime.now(timezone.utc).isoformat(),
        }

        filename = f"page_{self.counter:04}.json"
        filepath = self.output_dir / filename

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        self.counter += 1
        return filepath