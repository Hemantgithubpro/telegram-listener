from telethon import TelegramClient
from dotenv import load_dotenv
import os

load_dotenv()

client = TelegramClient(
    os.getenv("SESSION_NAME"),
    int(os.getenv("API_ID")),
    os.getenv("API_HASH")
)

async def main():
    async for dialog in client.iter_dialogs():
        print(dialog.name)

with client:
    client.loop.run_until_complete(main())