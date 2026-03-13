from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    load_dotenv = None


@dataclass(frozen=True)
class AppConfig:
    telegram_token: str | None
    user_chat_id: str | None
    markdown_url: str | None
    ia_provider: str
    ia_api_key: str | None
    tts_provider: str | None
    sqlite_path: Path
    output_dir: Path
    orchestrator_model: str
    specialist_model: str
    agent_max_steps: int
    agent_timeout_seconds: int
    agent_ruleset_path: Path
    log_level: str

    @classmethod
    def from_env(cls) -> "AppConfig":
        if load_dotenv is not None:
            load_dotenv(override=False)

        return cls(
            telegram_token=_optional("TELEGRAM_TOKEN"),
            user_chat_id=_optional("USER_CHAT_ID"),
            markdown_url=_optional("MARKDOWN_URL"),
            ia_provider=os.getenv("IA_PROVIDER", "openai"),
            ia_api_key=_optional("IA_API_KEY"),
            tts_provider=_optional("TTS_PROVIDER"),
            sqlite_path=Path(os.getenv("SQLITE_PATH", "/app/data/updaily.db")),
            output_dir=Path(os.getenv("OUTPUT_DIR", "/app/data/outputs")),
            orchestrator_model=os.getenv("ORCHESTRATOR_MODEL", "gpt-4.1-mini"),
            specialist_model=os.getenv("SPECIALIST_MODEL", "gpt-4.1-mini"),
            agent_max_steps=int(os.getenv("AGENT_MAX_STEPS", "8")),
            agent_timeout_seconds=int(os.getenv("AGENT_TIMEOUT_SECONDS", "300")),
            agent_ruleset_path=Path(
                os.getenv("AGENT_RULESET_PATH", "_docs/ia-context/project-overlay/rules.md")
            ),
            log_level=os.getenv("LOG_LEVEL", "INFO"),
        )


def _optional(name: str) -> str | None:
    value = os.getenv(name)
    return value if value else None
