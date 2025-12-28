from dotenv import load_dotenv
from typing import Annotated, List, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.mongodb import MongoDBSaver
from openai import OpenAI
import os
import operator 

load_dotenv()

# 1. Setup Client
client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# 2. Define State (The Memory Structure)
class State(TypedDict):
    # Annotated[list, operator.add] tells LangGraph: 
    # "Don't delete old messages, just ADD new ones to this list"
    messages: Annotated[List[dict], operator.add]

# 3. The Chatbot Node (The Logic)
def chatbot(state: State):
    # Get the history from MongoDB (or empty list if first run)
    history = state.get("messages", [])
    
    # We send the FULL history to the LLM so it remembers context
    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=history # <--- Sending Everything!
    )
    
    ai_message = response.choices[0].message.content
    
    # We return ONLY the new message. 
    # Because of 'operator.add' above, LangGraph will append this to the DB automatically.
    return {"messages": [{"role": "assistant", "content": ai_message}]}

# 4. Build Graph
builder = StateGraph(State)
builder.add_node("chatbot", chatbot)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

# 5. Run with MongoDB Memory
DB_URI = "mongodb://admin:admin@localhost:27017"

try:
    with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
        graph = builder.compile(checkpointer=checkpointer)
        
        # Using the same thread_id ("sar") means we resume the same chat
        config = {"configurable": {"thread_id": "sar"}}

        print("\n💬 Chat Loop (Type 'exit' to quit)")
        while True:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]: break

            # Prepare the new user message
            new_message = {"role": "user", "content": user_input}

            # Invoke graph with the NEW message
            # The 'messages' key here will be ADDED to the history in MongoDB
            result = graph.invoke(
                {"messages": [new_message]}, 
                config
            )

            # Print the last message (the AI's response)
            print(f"AI: {result['messages'][-1]['content']}")

except Exception as e:
    print(f"❌ Error: {e}")