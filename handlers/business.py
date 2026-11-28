from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from config import settings

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "Привет! Я EvaModBot. Бот запущен и готов к работе."
    )


@router.business_message()
async def business_message_handler(message: Message):
    if not message.business_connection_id:
        return

    allowed_ids = settings.business_allowed_chat_ids

    if allowed_ids and message.chat.id not in allowed_ids:
        return

    if settings.business_auto_reply:
        await message.bot.send_message(
            chat_id=message.chat.id,
            text=settings.business_auto_reply_text,
            business_connection_id=message.business_connection_id,
        )
