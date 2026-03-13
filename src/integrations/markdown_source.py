from __future__ import annotations

from urllib.error import URLError
from urllib.request import urlopen


class MarkdownSourceClient:
    def fetch(self, url: str) -> str:
        try:
            with urlopen(url, timeout=20) as response:
                return response.read().decode("utf-8")
        except URLError as exc:
            raise RuntimeError(f"failed to fetch markdown source: {exc}") from exc
