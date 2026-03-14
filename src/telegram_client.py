import os
import asyncio
from telethon import TelegramClient
from dotenv import load_dotenv
from .db import save_message

load_dotenv()

# Telegram API Credentials
API_ID = os.getenv("TG_API_ID")
API_HASH = os.getenv("TG_API_HASH")
PHONE = os.getenv("TG_PHONE")
# Session file path relative to the data folder as per GEMINI.md
SESSION_PATH = os.path.join("data", "tele_digest_session")

async def fetch_messages(channel_usernames, limit=100):
    """Fetches recent messages from a list of Telegram channels."""
    if not API_ID or not API_HASH:
        raise ValueError("TG_API_ID and TG_API_HASH must be set in .env")

    async with TelegramClient(SESSION_PATH, int(API_ID), API_HASH) as client:
        # If not authorized, the client will prompt for the code in the terminal
        if not await client.is_user_authorized():
            if not PHONE:
                raise ValueError("TG_PHONE must be set in .env for first-time authorization")
            await client.send_code_request(PHONE)
            try:
                # The user will need to enter the code here
                code = input('Enter the code you received on Telegram: ')
                await client.sign_in(PHONE, code)
            except Exception as e:
                print(f"Authorization failed: {e}")
                return

        for username in channel_usernames:
            print(f"Fetching messages from: {username}")
            try:
                async for message in client.iter_messages(username, limit=limit):
                    if message.text:
                        save_message(
                            channel_id=username,
                            message_id=message.id,
                            date=message.date.isoformat(),
                            sender_id=message.sender_id,
                            text=message.text
                        )
            except Exception as e:
                print(f"Error fetching from {username}: {e}")

if __name__ == "__main__":
    # Example usage
    import sys
    if len(sys.argv) > 1:
        channels = sys.argv[1:]
        asyncio.run(fetch_messages(channels))
    else:
        print("Please provide channel usernames as arguments.")
