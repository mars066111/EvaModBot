import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import settings
from database import Database
from handlers.business import router as business_router


async def main():
    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO)
    )

    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()

    db = Database(settings.database_path)
    await db.connect()

    dp["db"] = db
    dp.include_router(business_router)

    try:
        await dp.start_polling(bot)
    finally:
        await db.close()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
