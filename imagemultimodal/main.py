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


response = client.chat.completions.create(
    # 3. FIXED: Use a valid Groq model name (Llama 3 is standard)
    model="meta-llama/llama-4-scout-17b-16e-instruct", 
    
    messages=[
              {
                  "role":"user",
                  "content":[
                      {"type":"text","text":"sse the image and tell the actions like descrition."},
                      {"type":"image_url","image_url":{"url" : "https://images.pexels.com/photos/13215205/pexels-photo-13215205.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2"}} 
                  ]
              }])

print("response:",response.choices[0].message.content)