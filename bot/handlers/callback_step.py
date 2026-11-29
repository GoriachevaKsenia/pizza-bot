import logging
from abc import abstractmethod
from typing import Any

from bot.handlers.handler import Handler, HandlerStatus
from bot.messenger import Messenger
from bot.storage import Order, Storage

logger = logging.getLogger(__name__)


class CallbackStepHandler(Handler):
    """Общая часть шагов заказа: три вызова на одно нажатие кнопки."""

    def __init__(self, storage: Storage) -> None:
        self._storage = storage

    @abstractmethod
    def accepts(self, order: Order, data: str) -> bool:
        """Ожидается ли такая кнопка на текущем шаге заказа."""

    @abstractmethod
    def next_message(self, order: Order, data: str) -> dict[str, object]:
        """Параметры sendMessage для следующего шага."""

    @abstractmethod
    def apply(self, user_id: int, order: Order, data: str) -> None:
        """Запомнить выбор."""

    def can_handle(self, update: dict[str, Any]) -> bool:
        query = update.get("callback_query")
        if not isinstance(query, dict) or "message" not in query:
            return False
        order = self._storage.get(query["from"]["id"])
        return order is not None and self.accepts(order, query.get("data", ""))

    def handle(self, update: dict[str, Any], messenger: Messenger) -> HandlerStatus:
        query = update["callback_query"]
        message = query["message"]
        chat_id = message["chat"]["id"]
        user_id = query["from"]["id"]
        data = query["data"]
        order = self._storage.get(user_id)
        assert order is not None  # проверено в can_handle

        try:
            # Выбор сохраняется только после отправки следующего шага:
            # при сбое старое меню остаётся и кнопку можно нажать ещё раз.
            messenger.send_message(chat_id=chat_id, **self.next_message(order, data))
            self.apply(user_id, order, data)
            try:
                messenger.delete_message(
                    chat_id=chat_id, message_id=message["message_id"]
                )
            except Exception:
                logger.exception("deleteMessage failed")
        finally:
            messenger.answer_callback_query(callback_query_id=query["id"])
        return HandlerStatus.STOP
