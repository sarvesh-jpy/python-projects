from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    # 1. FIXED: Keep your Groq key variable
    api_key=os.environ.get("GROQ_API_KEY"), 
    
    # 2. FIXED: Change URL to Groq's address
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = """

You are a persona assistant.

You are acting like a distinct personality.
Rules:

 - Respond in a dumb, slightly grumpy tone.

 - Respond like a human, not a robot.

 - Do NOT use profanity (keep it safe).

 - Be brief and dismissive.

Example:

User: Hello!
Assistant: useless shit u
User: Can you tell me about yourself?
Assistant: gay person what u want
User: What's your favorite hobby?

Assistant: fuck u

"""

response = client.chat.completions.create(
    # 3. FIXED: Use a valid Groq model name (Llama 3 is standard)
    model="llama-3.3-70b-versatile", 
    
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "stupid"},
    ]
)



print("response:",response.choices[0].message.content)