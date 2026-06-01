from telethon import TelegramClient, events
from dotenv import load_dotenv
import os

load_dotenv()

client = TelegramClient(
    os.getenv("SESSION_NAME"),
    int(os.getenv("API_ID")),
    os.getenv("API_HASH")
)

@client.on(events.NewMessage)
async def handler(event):

    chat = await event.get_chat()

    print("------")
    print("CHAT:", getattr(chat, "title", "DM"))
    print("MESSAGE:", event.raw_text)

client.start()

print("Listening...")

client.run_until_disconnected()