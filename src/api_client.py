import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def ask(prompt: str) -> str:
    """Send a prompt to Claude and return the response."""
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=256,
        messages=[{"role": "user", "content": prompt}]
    )
    if message.content and len(message.content) > 0:
    	return message.content[0].text
    return ""

if __name__ == "__main__":
    response = ask("What is the capital of France?")
    print(response)