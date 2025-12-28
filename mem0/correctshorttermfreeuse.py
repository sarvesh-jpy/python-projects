from dotenv import load_dotenv
from mem0 import Memory
from openai import OpenAI
import os
import json

# 1. Load Env
load_dotenv()
groq_api_key = os.environ.get("GROQ_API_KEY")

# 2. Setup Client
client = OpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1"
)

# 3. Configure Mem0
config = {
    "version": "v1.1",
    "embedder": {
        "provider": "huggingface",
        "config": {
            "model": "sentence-transformers/all-MiniLM-L6-v2"
        }
    },
    "llm": {
        "provider": "openai",
        "config": {
            "api_key": groq_api_key, 
            "model": "llama-3.3-70b-versatile",
            "openai_base_url": "https://api.groq.com/openai/v1" 
        }
    },
    "graph_store":{
         "provider":"neo4j",
         "config":{
             "url": "neo4j+s://8eef0489.databases.neo4j.io",
             "username":"neo4j",
             "password":"XW_92i3YYkMW6Hbf1INw1XRUDftHk3iLAYTWs31gjzs"
         }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333,
            "collection_name": "dary_boss" 
        }
    }
}

mem_client = Memory.from_config(config)

print("🤖 Chatbot Ready! (Type 'exit' to quit)")

while True: 
    user_query = input("\nYou: ")
    if user_query.lower() in ["exit", "quit"]:
        break

    # Search Memory
    raw_search = mem_client.search(query=user_query, user_id="sarvesh")

    # 👇 FIXED: EXTRACT THE ACTUAL DATA LIST
    # If raw_search is a dictionary (e.g. {'results': [...]}), get the list inside.
    if isinstance(raw_search, dict):
        memory_list = raw_search.get("results", [])
    elif isinstance(raw_search, list):
        memory_list = raw_search
    else:
        memory_list = []

    # Format the memories safely
    memories_text = []
    for mem in memory_list:
        # Get 'memory' content, defaulting to empty string if missing
        text = mem.get('memory', '')
        if text:
            memories_text.append(text)
    
    print(f"🧠 Context found: {memories_text}")

    # Create System Prompt
    system_prompt_content = f"""
    You are a helpful assistant with memory.
    Here is context about the user from previous conversations:
    {json.dumps(memories_text)}
    """

    # Generate Answer
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt_content},
            {"role": "user", "content": user_query}
        ]
    )

    ai_response = response.choices[0].message.content
    print(f"AI: {ai_response}")

    # Save to Memory
    mem_client.add(
        user_id="sarvesh",
        messages=[
            {"role": "user", "content": user_query},
            {"role": "assistant", "content": ai_response}
        ]
    )

    print("✅ Memory has been saved")