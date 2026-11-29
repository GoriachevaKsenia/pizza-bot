from typing import override

from bot.catalog import DRINKS, SIZES
from bot.handlers.callback_step import CallbackStepHandler
from bot.keyboards import inline_keyboard
from bot.storage import Order


class CallbackSizeHandler(CallbackStepHandler):
    """Выбран размер → меню напитков."""

    @override
    def accepts(self, order: Order, data: str) -> bool:
        return order.pizza is not None and order.size is None and data in SIZES

    @override
    def next_message(self, order: Order, data: str) -> dict[str, object]:
        return {"text": "Выберите напиток:", "reply_markup": inline_keyboard(DRINKS)}

    @override
    def apply(self, user_id: int, order: Order, data: str) -> None:
        self._storage.save(user_id, Order(pizza=order.pizza, size=data))
