from typing import Any

from bot.handlers.handler import Handler, HandlerStatus
from bot.messenger import Messenger


class CallbackUnknownHandler(Handler):
    """Неизвестная или устаревшая кнопка: только подтверждаем нажатие."""

    def can_handle(self, update: dict[str, Any]) -> bool:
        return "callback_query" in update

    def handle(self, update: dict[str, Any], messenger: Messenger) -> HandlerStatus:
        messenger.answer_callback_query(
            callback_query_id=update["callback_query"]["id"]
        )
        return HandlerStatus.STOP
