from typing import Any

from bot.catalog import PIZZAS
from bot.handlers.handler import Handler, HandlerStatus
from bot.keyboards import inline_keyboard
from bot.messenger import Messenger
from bot.storage import Order, Storage


class MessageStartHandler(Handler):
    """/start: забывает прошлый выбор и показывает меню пицц."""

    def __init__(self, storage: Storage) -> None:
        self._storage = storage

    def can_handle(self, update: dict[str, Any]) -> bool:
        message = update.get("message")
        return isinstance(message, dict) and message.get("text") == "/start"

    def handle(self, update: dict[str, Any], messenger: Messenger) -> HandlerStatus:
        message = update["message"]
        self._storage.save(message["from"]["id"], Order())
        messenger.send_message(
            chat_id=message["chat"]["id"],
            text="Выберите пиццу:",
            reply_markup=inline_keyboard(PIZZAS),
        )
        return HandlerStatus.STOP
