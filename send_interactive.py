import os
import asyncio
from dotenv import load_dotenv
from telethon import TelegramClient

load_dotenv()

API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")
SESSION_NAME = os.getenv("SESSION_NAME", "my_session")

if not API_ID or not API_HASH:
    raise SystemExit("Please set API_ID and API_HASH in environment or .env")

client = TelegramClient(SESSION_NAME, int(API_ID), API_HASH)


def display_dialogs(dialogs):
    for i, d in enumerate(dialogs, start=1):
        name = getattr(d.entity, 'title', None) or getattr(d.entity, 'first_name', None) or getattr(d.entity, 'username', None) or 'Unknown'
        peer = getattr(d.entity, 'id', None)
        kind = 'channel' if getattr(d.entity, 'broadcast', False) else ('user' if getattr(d.entity, 'bot', False) or getattr(d.entity, 'first_name', None) else 'chat')
        print(f"[{i}] {name} — id:{peer} — {kind}")


async def pick_dialog():
    dialogs = await client.get_dialogs()
    while True:
        q = input("Search chats (empty to list recent): ").strip()
        if q:
            matches = [d for d in dialogs if q.lower() in (getattr(d.entity, 'title', '') or '').lower() or q.lower() in (getattr(d.entity, 'username', '') or '').lower() or q == str(getattr(d.entity, 'id', ''))]
        else:
            matches = dialogs[:30]

        if not matches:
            print("No matches. Try again.")
            continue

        display_dialogs(matches)

        sel = input("Select by number or enter exact username/id: ").strip()
        if not sel:
            continue

        # number selection
        if sel.isdigit():
            idx = int(sel) - 1
            if 0 <= idx < len(matches):
                return matches[idx].entity
            else:
                print("Invalid selection number")
                continue

        # try by id or username
        for d in matches:
            if sel == str(getattr(d.entity, 'id', '')) or sel.lstrip('@') == getattr(d.entity, 'username', ''):
                return d.entity

        # fallback: try to get entity directly
        try:
            ent = await client.get_entity(sel)
            return ent
        except Exception as e:
            print("Could not resolve selection:", e)
            continue


async def main():
    async with client:
        print("Fetching dialogs...")
        entity = await pick_dialog()
        print("Selected:", getattr(entity, 'title', None) or getattr(entity, 'username', None) or getattr(entity, 'first_name', None))

        print("Enter message. End with an empty line.")
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line == "":
                break
            lines.append(line)

        if not lines:
            print("No message entered. Aborting.")
            return

        message = "\n".join(lines)
        await client.send_message(entity, message)
        print("Message sent.")


if __name__ == '__main__':
    asyncio.run(main())
