import logging
from aiogram import Router
from aiogram.types import Message
from evamodbot.config import settings
router = Router()
log = logging.getLogger(__name__)
@router.business_message()
async def business_message(message: Message):
    if message.chat.id not in settings.business_allowed_chat_ids:
        return
    log.info("Business message received: %s", message.chat.id)
    if not settings.business_auto_reply:
        return
    if not message.business_connection_id:
        return
    await message.bot.send_message(
        chat_id=message.chat.id,
        text=settings.business_auto_reply_text,
        business_connection_id=message.business_connection_id
    )
