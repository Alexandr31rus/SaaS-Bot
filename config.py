import os

from dotenv import load_dotenv

load_dotenv()

_token = os.getenv("BOT_TOKEN")
if not _token:
    raise ValueError("BOT_TOKEN не найден!")

TG_TOKEN: str = _token
