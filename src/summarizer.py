import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def summarize_messages(messages):
    """Summarizes a list of messages using the Gemini model."""
    if not GEMINI_API_KEY:
        return "GEMINI_API_KEY not found in .env. Skipping summarization."
    
    if not messages:
        return "No messages to summarize."

    # Model choice
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # Construct prompt
    prompt = "Summarize the following Telegram messages into clear, information-dense Markdown bullet points. Focus on key updates and themes:\n\n"
    prompt += "\n".join([f"- {m}" for m in messages])

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error during summarization: {e}"

if __name__ == "__main__":
    # Test summary
    test_msgs = ["First message", "Second message about something important"]
    print(summarize_messages(test_msgs))
