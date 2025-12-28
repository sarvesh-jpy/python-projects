from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Optional,Literal
from langgraph.graph import StateGraph ,START, END
from openai import OpenAI
import os
load_dotenv()

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

class state(TypedDict):
    user_query  : str
    llm_output : Optional[str]
    is_good_query : Optional[bool]

def chatbot (state:state):
    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[
            {
                "role":"user", "content": state.get("user_query")
              
            }
            


        ])
    state["llm_output"] = response.choices[0].message.content
    return state 
def evalaute_reponse(state:state) -> Literal["chatbot_groo","ENDnode"]:
    if False:
        return "ENDnode"
    else:
        return "chatbot_groo"   

def chatbot_groo (state:state):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"user", "content": state.get("user_query")
              
            }
            


        ])
    state["llm_output"] = response.choices[0].message.content
    return state 

def end_node(state:state):
    return state


graph_builder = StateGraph(state)


graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_groo", chatbot_groo)
graph_builder.add_node("end_node", end_node)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "end_node")


graph_builder.add_edge("chatbot_groo", "end_node")
graph_builder.add_edge("end_node", END)


graph = graph_builder.compile()

updated_state = graph.invoke(state(user_query="Hello, can you help me with Groq LLM?"))
print (updated_state)