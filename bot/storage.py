"""Абстрактное хранилище незавершённых заказов."""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    pizza: str | None = None
    size: str | None = None


class Storage(ABC):
    @abstractmethod
    def get(self, user_id: int) -> Order | None:
        """Вернуть незавершённый заказ пользователя или None."""

    @abstractmethod
    def save(self, user_id: int, order: Order) -> None:
        """Создать или полностью заменить заказ пользователя."""

    @abstractmethod
    def delete(self, user_id: int) -> None:
        """Удалить заказ пользователя."""
