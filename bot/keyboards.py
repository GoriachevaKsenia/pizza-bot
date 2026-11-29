from typing import Any


def inline_keyboard(items: dict[str, str]) -> dict[str, Any]:
    """Клавиатура из пунктов каталога: по кнопке в ряд."""
    return {
        "inline_keyboard": [
            [{"text": label, "callback_data": code}] for code, label in items.items()
        ]
    }


def start_keyboard() -> dict[str, Any]:
    """Кнопка /start под строкой ввода: нажатие отправляет её текст."""
    return {
        "keyboard": [[{"text": "/start"}]],
        "resize_keyboard": True,
        "one_time_keyboard": True,
    }
