from __future__ import annotations


class TelegramClient:
    def __init__(self, token: str | None, chat_id: str | None) -> None:
        self.token = token
        self.chat_id = chat_id

    def can_deliver(self) -> bool:
        return bool(self.token and self.chat_id)

    def send_message(self, text: str) -> dict[str, object]:
        if not self.can_deliver():
            return {
                "delivered": False,
                "reason": "telegram-disabled",
                "message_preview": text[:120],
            }

        return {
            "delivered": False,
            "reason": "telegram-stub",
            "message_preview": text[:120],
        }
