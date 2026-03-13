from __future__ import annotations

from dataclasses import dataclass

from agent_runtime.config import AppConfig
from integrations.telegram_client import TelegramClient
from skills.base import SkillContext


@dataclass
class DispatchTelegramSkill:
    config: AppConfig
    name: str = "dispatch_telegram"

    def execute(self, context: SkillContext, payload: dict[str, object]) -> dict[str, object]:
        client = TelegramClient(self.config.telegram_token, self.config.user_chat_id)
        delivery = client.send_message(str(payload["briefing_markdown"]))
        delivery["artifact_dir"] = payload["artifact_dir"]
        return delivery
