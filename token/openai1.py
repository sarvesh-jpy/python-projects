from openai import OpenAI
from dotenv import load_dotenv
import os

# Force Python to look for .env in the same folder
load_dotenv()

# Check if the key was found
my_key = os.getenv("OPENAI_API_KEY")

if my_key is None:
    print("❌ ERROR: I still cannot find the .env file or the key inside it.")
else:
    print("✅ SUCCESS: Key found! Sending message to GPT...")
    
    # Run the bot
    client = OpenAI() 
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Say 'Hello World'!"}]
    )
    print("🤖 GPT SAYS:", response.choices[0].message.content)