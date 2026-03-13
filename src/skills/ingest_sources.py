from __future__ import annotations

from dataclasses import dataclass

from agent_runtime.config import AppConfig
from integrations.markdown_source import MarkdownSourceClient
from skills.base import SkillContext


@dataclass
class IngestSourcesSkill:
    config: AppConfig
    name: str = "ingest_sources"

    def execute(self, context: SkillContext, payload: dict[str, object]) -> dict[str, object]:
        markdown = ""
        warnings: list[str] = []

        if self.config.markdown_url:
            try:
                markdown = MarkdownSourceClient().fetch(self.config.markdown_url)
            except RuntimeError as exc:
                warnings.append(str(exc))
        else:
            warnings.append("MARKDOWN_URL not configured; running in bootstrap mode")

        niches = self._parse_markdown(markdown)
        source_count = sum(len(niche["sources"]) for niche in niches)

        return {
            "markdown_loaded": bool(markdown),
            "source_count": source_count,
            "niches": niches,
            "warnings": warnings,
            "trace": [self.name],
        }

    def _parse_markdown(self, markdown: str) -> list[dict[str, object]]:
        niches: list[dict[str, object]] = []
        current: dict[str, object] | None = None
        pending_source: dict[str, str] | None = None

        for raw_line in markdown.splitlines():
            line = raw_line.strip()
            if not line:
                continue

            if line.startswith("## "):
                name = line[3:].strip("[] ")
                current = {"name": name, "sources": []}
                niches.append(current)
                pending_source = None
                continue

            if line.startswith("- ") and current is not None:
                pending_source = {"url": line[2:].strip(), "guidance": ""}
                current["sources"].append(pending_source)
                continue

            if line.startswith(">") and pending_source is not None:
                pending_source["guidance"] = line[1:].strip()

        return niches
