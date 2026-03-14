import os
import pytest
import sqlite3
from src.db import init_db, save_message, get_messages_since
from datetime import datetime, timedelta

# Temporary database path for testing
TEST_DB_PATH = "data/test_digest.db"

@pytest.fixture(autouse=True)
def setup_test_db(monkeypatch):
    """Overrides the database path to a test one and ensures it is clean."""
    monkeypatch.setenv("DATABASE_PATH", TEST_DB_PATH)
    if os.path.exists(TEST_DB_PATH):
        os.remove(TEST_DB_PATH)
    init_db()
    yield
    # Cleanup after test
    if os.path.exists(TEST_DB_PATH):
        os.remove(TEST_DB_PATH)

def test_init_db():
    """Checks if the database is initialized properly."""
    assert os.path.exists(TEST_DB_PATH)
    conn = sqlite3.connect(TEST_DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='messages'")
    assert cursor.fetchone() is not None
    conn.close()

def test_save_and_get_message():
    """Tests saving and retrieving messages."""
    now_iso = datetime.now().isoformat()
    save_message("test_channel", 1, now_iso, "123", "Test message content")
    
    # Retrieve messages since 1 hour ago
    since_date = (datetime.now() - timedelta(hours=1)).isoformat()
    messages = get_messages_since(since_date)
    
    assert len(messages) == 1
    assert messages[0] == "Test message content"

def test_duplicate_message_ignore():
    """Ensures duplicate messages (same channel_id and message_id) are ignored."""
    now_iso = datetime.now().isoformat()
    save_message("channel1", 100, now_iso, "user1", "Message 1")
    save_message("channel1", 100, now_iso, "user1", "Message 1 duplicate")
    
    messages = get_messages_since((datetime.now() - timedelta(hours=1)).isoformat())
    assert len(messages) == 1
    assert messages[0] == "Message 1"
