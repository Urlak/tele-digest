import asyncio
import os
import argparse
from datetime import datetime, timedelta
from dotenv import load_dotenv

from .db import init_db, get_messages_since
from .telegram_client import fetch_messages
from .summarizer import summarize_messages

load_dotenv()

async def main():
    parser = argparse.ArgumentParser(description="Telegram Digest Tool")
    parser.add_argument("--channels", nargs="+", help="List of Telegram channel usernames to fetch.")
    parser.add_argument("--limit", type=int, default=50, help="Number of messages to fetch per channel.")
    parser.add_argument("--since", type=int, default=24, help="Fetch messages from the last X hours.")
    args = parser.parse_args()

    # Initialize the database
    init_db()

    # Determine channels to fetch
    channels = args.channels
    if not channels:
        # Check if channels are provided in .env
        env_channels = os.getenv("CHANNELS")
        if env_channels:
            channels = [c.strip() for c in env_channels.split(",")]
        else:
            print("No channels provided. Use --channels or set CHANNELS in .env")
            return

    # Fetch messages from Telegram
    print(f"Starting message fetch from: {', '.join(channels)}")
    await fetch_messages(channels, limit=args.limit)

    # Calculate 'since' date
    since_date = (datetime.now() - timedelta(hours=args.since)).isoformat()
    
    # Retrieve messages for summarization
    messages = get_messages_since(since_date)
    print(f"Found {len(messages)} messages for summarization since {since_date}")

    if messages:
        # Summarize messages using Gemini
        summary = summarize_messages(messages)
        print("\n=== Telegram Digest Summary ===\n")
        print(summary)
        print("\n===============================\n")
    else:
        print("No messages found to summarize for the given timeframe.")

if __name__ == "__main__":
    asyncio.run(main())
