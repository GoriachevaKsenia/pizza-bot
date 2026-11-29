from typing import override

from bot.catalog import DRINKS, PIZZAS, SIZES
from bot.handlers.callback_step import CallbackStepHandler
from bot.keyboards import start_keyboard
from bot.storage import Order


class CallbackDrinkHandler(CallbackStepHandler):
    """Выбран напиток → итог заказа."""

    @override
    def accepts(self, order: Order, data: str) -> bool:
        return order.size is not None and data in DRINKS

    @override
    def next_message(self, order: Order, data: str) -> dict[str, object]:
        assert order.pizza is not None and order.size is not None
        return {
            "text": (
                "Ваш заказ:\n"
                f"Пицца: {PIZZAS[order.pizza]}\n"
                f"Размер: {SIZES[order.size]}\n"
                f"Напиток: {DRINKS[data]}"
            ),
            "reply_markup": start_keyboard(),
        }

    @override
    def apply(self, user_id: int, order: Order, data: str) -> None:
        self._storage.delete(user_id)
