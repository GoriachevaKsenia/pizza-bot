import itertools
import os
import tempfile
import unittest
from typing import Any

from fake import Fake

from bot.catalog import DRINKS, PIZZAS, SIZES
from bot.dispatcher import Dispatcher
from bot.handlers import get_handlers
from bot.messenger import Messenger
from bot.sqlite_storage import SqliteStorage

THREE_CALLS = ["answerCallbackQuery", "deleteMessage", "sendMessage"]


def start(user_id: int = 1) -> dict[str, Any]:
    message = {"text": "/start", "from": {"id": user_id}, "chat": {"id": 10}}
    return {"update_id": 1, "message": message}


def press(data: str, user_id: int = 1) -> dict[str, Any]:
    query = {
        "id": "cb",
        "from": {"id": user_id},
        "data": data,
        "message": {"message_id": 5, "chat": {"id": 10}},
    }
    return {"update_id": 1, "callback_query": query}


class OrderTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.db_path = os.path.join(directory.name, "bot.db")
        self.calls: list[tuple[str, dict[str, Any]]] = []
        self.restart()

    def restart(self) -> None:
        def record(method):
            return lambda **params: self.calls.append((method, params))

        messenger: Messenger = Fake(
            {
                "send_message": record("sendMessage"),
                "delete_message": record("deleteMessage"),
                "answer_callback_query": record("answerCallbackQuery"),
            }
        )
        self.dispatcher = Dispatcher(messenger)
        self.dispatcher.add_handlers(*get_handlers(SqliteStorage(self.db_path)))

    def dispatch(self, update: dict[str, Any]) -> list[str]:
        self.calls.clear()
        self.dispatcher.dispatch(update)
        return sorted(method for method, _ in self.calls)

    def sent_text(self) -> str:
        return next(p["text"] for method, p in self.calls if method == "sendMessage")

    def test_all_combinations_survive_restarts(self) -> None:
        for pizza, size, drink in itertools.product(PIZZAS, SIZES, DRINKS):
            self.dispatch(start())
            for data in (pizza, size, drink):
                self.restart()
                self.assertEqual(self.dispatch(press(data)), THREE_CALLS)
            for label in (PIZZAS[pizza], SIZES[size], DRINKS[drink]):
                self.assertIn(label, self.sent_text())

    def test_start_forgets_previous_choice(self) -> None:
        self.dispatch(start())
        self.dispatch(press("pepperoni"))
        self.dispatch(start())

        self.assertEqual(self.dispatch(press("small")), ["answerCallbackQuery"])

    def test_users_are_independent(self) -> None:
        self.dispatch(start(user_id=1))
        self.dispatch(start(user_id=2))
        self.dispatch(press("pepperoni", user_id=1))
        self.dispatch(press("hawaiian", user_id=2))
        self.dispatch(press("small", user_id=1))
        self.dispatch(press("tea", user_id=1))

        self.assertIn(PIZZAS["pepperoni"], self.sent_text())

    def test_foreign_input(self) -> None:
        update = start()
        update["message"]["text"] = "привет"

        self.assertEqual(self.dispatch(update), [])
        self.assertEqual(self.dispatch(press("???")), ["answerCallbackQuery"])
