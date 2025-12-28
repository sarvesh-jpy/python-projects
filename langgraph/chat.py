from dotenv import load_dotenv


from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph ,START, END
from langchain.chat_models import init_chat_model

load_dotenv()

llm = init_chat_model(
    model = "meta-llama/llama-4-scout-17b-16e-instruct",
    model_provider = "groq")




# the messages are stord in list history
class state(TypedDict):
    messages: Annotated[list, add_messages]

def models(state:state):
    response = llm.invoke(state["messages"])
    return {"messages": response}

def samplenode(state : state):
    print("\n\nsamplenode called", state)
    return {"messages": ["Hello! How can I assist you today? iam samplenode"]}

#to build the graph struture
graph_builder = StateGraph(state)

graph_builder.add_node("chatbot", models)
graph_builder.add_node("samplenode", samplenode)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "samplenode")
graph_builder.add_edge("samplenode", END)

graph = graph_builder.compile()

updated_state = graph.invoke(state(messages=["hi iam sarvesh"]))
#3 edges in total
print("\n\nupdated_state", updated_state)