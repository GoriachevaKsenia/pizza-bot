"""Реализация хранилища на встроенном sqlite3."""

import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Any

from bot.storage import Order, Storage


class SqliteStorage(Storage):
    def __init__(self, path: str) -> None:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self._path = path
        self._execute(
            "CREATE TABLE IF NOT EXISTS orders ("
            "user_id INTEGER PRIMARY KEY, pizza TEXT, size TEXT)"
        )

    def _execute(
        self, sql: str, params: tuple[object, ...] = ()
    ) -> tuple[Any, ...] | None:
        # closing закрывает соединение, второй контекст делает commit или rollback.
        with closing(sqlite3.connect(self._path)) as connection, connection:
            row: tuple[Any, ...] | None = connection.execute(sql, params).fetchone()
        return row

    def get(self, user_id: int) -> Order | None:
        row = self._execute(
            "SELECT pizza, size FROM orders WHERE user_id = ?", (user_id,)
        )
        return Order(*row) if row else None

    def save(self, user_id: int, order: Order) -> None:
        self._execute(
            "INSERT OR REPLACE INTO orders (user_id, pizza, size) VALUES (?, ?, ?)",
            (user_id, order.pizza, order.size),
        )

    def delete(self, user_id: int) -> None:
        self._execute("DELETE FROM orders WHERE user_id = ?", (user_id,))
