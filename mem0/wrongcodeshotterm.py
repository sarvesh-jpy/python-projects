from dotenv import load_dotenv
from mem0 import Memory
from openai import OpenAI
import os
load_dotenv()

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

config = {
    "version" : "v1.1",
    "embedder": {
        "provider" : "openai",
        "config"  : {"api_key" : client, "model" : "meta-llama/llama-4-scout-17b-16e-instruct"}
    },
    "llm": {
        "provider" : "openai",
        "config"  : {"api_key" : client, "model" : "llama-3.3-70b-versatile"}

    },
     "vector_store": {
         "provider" : "qdrant",
         "config": {
             "host": "localhost",
             "port" : 6333
         }
     }
}


mem_client = Memory.from_config(config)

user_query = input (">")

response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    messages=[
        {"role" : "user","content":user_query}
    ]
)

ai_response = response.choices[0].message.content

print("AI:",ai_response)

mem_client.add(
    user_id = "sarvesh",
    messages=[
        {"role":"user","content":user_query},
        {"role":"assistant","content":ai_response}
    ]
)

print("memory has been saved")
