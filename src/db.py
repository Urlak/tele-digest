import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_path():
    """Returns the current database path from environment or default."""
    return os.getenv("DATABASE_PATH", "data/digest.db")

def init_db():
    """Initializes the database and creates necessary tables."""
    db_path = get_db_path()
    # Ensure the directory exists
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Table for storing raw messages
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            channel_id TEXT,
            message_id INTEGER,
            date TEXT,
            sender_id TEXT,
            text TEXT,
            UNIQUE(channel_id, message_id)
        )
    ''')
    
    # Table for storing summaries
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS summaries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            summary_text TEXT,
            channels_included TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

def save_message(channel_id, message_id, date, sender_id, text):
    """Saves a single message to the database."""
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO messages (channel_id, message_id, date, sender_id, text)
            VALUES (?, ?, ?, ?, ?)
        ''', (str(channel_id), message_id, date, str(sender_id), text))
        conn.commit()
    except Exception as e:
        print(f"Error saving message: {e}")
    finally:
        conn.close()

def get_messages_since(start_date):
    """Retrieves messages since a certain date for summarization."""
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()
    cursor.execute('SELECT text FROM messages WHERE date >= ?', (start_date,))
    messages = [row[0] for row in cursor.fetchall() if row[0]]
    conn.close()
    return messages

if __name__ == "__main__":
    init_db()
    print(f"Database initialized at {get_db_path()}")
