# pizza-bot

Telegram-бот заказа пиццы: `/start` → пицца → размер → напиток → итог. Незавершённый заказ каждого пользователя хранится в SQLite и переживает перезапуск.

Архитектура: `long_polling` → `Dispatcher` → `Handler`-ы; вся работа с мессенджером идёт через интерфейс `Messenger`, с базой — через интерфейс `Storage` (DIP). Реализации — `TelegramMessenger` и `SqliteStorage`.

Переменные окружения: `TELEGRAM_TOKEN` (обязательна), `TELEGRAM_BASE_URL` (по умолчанию `https://api.telegram.org`), `DB_PATH` (по умолчанию `data/bot.db`, в Docker `/data/bot.db`).

Посторонний текст бот игнорирует; на неизвестную или устаревшую кнопку только отвечает `answerCallbackQuery`.

```sh
make install   # ruff, mypy
make check     # форматирование, линтер, типы, тесты
make build     # Docker-образ
TELEGRAM_TOKEN=... python -m bot
docker run -e TELEGRAM_TOKEN=... -v pizza-data:/data pizza-bot
```
