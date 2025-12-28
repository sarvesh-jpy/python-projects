from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key="AIzaSyDiYiEgQveel-xK_-fFFBOe_g_VSEXFRxY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai"

)

#zero shot promptinh
SYSTEM_PROMPT ="""you should only answers to coding related topics"""

response = client.chat.completions.create(
    model= "gemini-2.5-flash",
    messages=[
        {"role":"system","content": SYSTEM_PROMPT},
        {"role":"user","content" : "give me a python program"}

    ]
)
print(response.choices[0].message.content)