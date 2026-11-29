from bot.handlers.callback_drink import CallbackDrinkHandler
from bot.handlers.callback_pizza import CallbackPizzaHandler
from bot.handlers.callback_size import CallbackSizeHandler
from bot.handlers.callback_unknown import CallbackUnknownHandler
from bot.handlers.handler import Handler
from bot.handlers.message_start import MessageStartHandler
from bot.storage import Storage


def get_handlers(storage: Storage) -> list[Handler]:
    # CallbackUnknownHandler должен быть последним: он принимает любой callback.
    return [
        MessageStartHandler(storage),
        CallbackPizzaHandler(storage),
        CallbackSizeHandler(storage),
        CallbackDrinkHandler(storage),
        CallbackUnknownHandler(),
    ]
