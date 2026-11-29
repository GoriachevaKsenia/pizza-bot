from typing import override

from bot.catalog import PIZZAS, SIZES
from bot.handlers.callback_step import CallbackStepHandler
from bot.keyboards import inline_keyboard
from bot.storage import Order


class CallbackPizzaHandler(CallbackStepHandler):
    """Выбрана пицца → меню размеров."""

    @override
    def accepts(self, order: Order, data: str) -> bool:
        return order.pizza is None and data in PIZZAS

    @override
    def next_message(self, order: Order, data: str) -> dict[str, object]:
        return {"text": "Выберите размер:", "reply_markup": inline_keyboard(SIZES)}

    @override
    def apply(self, user_id: int, order: Order, data: str) -> None:
        self._storage.save(user_id, Order(pizza=data))
