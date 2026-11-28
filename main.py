import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from evamodbot.config import settings
from evamodbot.database import Database
from evamodbot.handlers.business import router as business_router
from evamodbot.handlers.groups import router as groups_router
async def main():
    logging.basicConfig(level=logging.INFO)
    if not settings.bot_token:
        raise RuntimeError("BOT_TOKEN is missing")
    db = Database(settings.database_path)
    await db.initialize()
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    dp["db"] = db
    dp.include_router(business_router)
    dp.include_router(groups_router)
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())
