from telethon import TelegramClient
from dotenv import load_dotenv
import os
import argparse
import asyncio

load_dotenv()

client = TelegramClient(
    os.getenv("SESSION_NAME", "my_session"),
    int(os.getenv("API_ID")),
    os.getenv("API_HASH")
)

async def main(to, message):
    async with client:
        result = await client.send_message(to, message)
        print("Sent message to:", getattr(result, "peer_id", to))

def parse_args():
    p = argparse.ArgumentParser(description="Send a Telegram message using Telethon")
    p.add_argument("-t", "--to", required=True, help="Destination (username, user id, or chat)")
    p.add_argument("-m", "--message", help="Message text. If omitted, read from stdin.")
    return p.parse_args()

if __name__ == "__main__":
    args = parse_args()
    msg = args.message
    if not msg:
        try:
            msg = input("Message: ")
        except EOFError:
            msg = ""
    if not msg:
        print("No message provided; aborting.")
        raise SystemExit(1)
    asyncio.run(main(args.to, msg))
