import logging
import os
import signal
import sys

from bot.dispatcher import Dispatcher
from bot.handlers import get_handlers
from bot.long_polling import start_long_polling
from bot.sqlite_storage import SqliteStorage
from bot.telegram_messenger import TelegramMessenger

logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    messenger = TelegramMessenger(
        token=os.environ["TELEGRAM_TOKEN"],
        base_url=os.environ.get("TELEGRAM_BASE_URL") or "https://api.telegram.org",
    )
    storage = SqliteStorage(os.environ.get("DB_PATH") or "data/bot.db")
    dispatcher = Dispatcher(messenger)
    dispatcher.add_handlers(*get_handlers(storage))
    # В контейнере процесс получает PID 1 и без обработчика не реагирует на SIGTERM.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    logger.info("Бот заказа пиццы запущен!")
    try:
        start_long_polling(dispatcher, messenger)
    except KeyboardInterrupt:
        logger.info("Бот остановлен")


if __name__ == "__main__":
    main()
