from fastapi import FastAPI
from pydantic import BaseModel  # <--- 1. Import this
from ollama import Client

app = FastAPI()

client = Client(host="http://localhost:11434")

# 2. Define the "Shape" of your data
class ChatRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/chat")
def chat(request: ChatRequest): # <--- 3. Use the class here
    # 4. Access the message using .message
    response = client.chat(model="gemma:2b", messages=[
        {"role": "user", "content": request.message}
    ])
    
    # 5. Return a clean response
    return {"response": response['message']['content']}
