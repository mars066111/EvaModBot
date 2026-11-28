import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    bot_token: str = os.getenv("BOT_TOKEN", "")
    database_path: str = os.getenv(
        "DATABASE_PATH", "evamodbot.sqlite3"
    )
    business_allowed_chat_ids: list[int] = None
    business_auto_reply: bool = (
        os.getenv("BUSINESS_AUTO_REPLY", "false").lower() == "true"
    )
    business_auto_reply_text: str = os.getenv(
        "BUSINESS_AUTO_REPLY_TEXT",
        "Привет! Сообщение получено."
    )
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    def __post_init__(self):
        raw_ids = os.getenv("BUSINESS_ALLOWED_CHAT_IDS", "")
        self.business_allowed_chat_ids = [
            int(item.strip())
            for item in raw_ids.split(",")
            if item.strip()
        ]


settings = Settings()
