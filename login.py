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
    me = await client.get_me()

    print(f"Logged in as {me.first_name}")
    print(f"User ID: {me.id}")

with client:
    client.loop.run_until_complete(main())