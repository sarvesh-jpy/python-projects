from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field
from typing import Optional
import os
import requests
import json
import subprocess
load_dotenv()

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# --- 1. DEFINE THE STRUCTURE ---
class StepModel(BaseModel):
    step: str = Field(..., description="The step name: 'plan', 'tool', or 'output'")
    content: Optional[str] = Field(None, description="The reasoning or final message")
    tool: Optional[str] = Field(None, description="The name of the tool to call")
    input: Optional[str] = Field(None, description="The input argument for the tool")


def run_command(cmd: str):
    try:
        # subprocess.check_output captures the actual text output
        result = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT)
        return result.decode("utf-8").strip()  # Convert bytes to string
    except subprocess.CalledProcessError as e:
        return f"Error executing command: {e.output.decode('utf-8')}"
    except Exception as e:
        return f"Error: {str(e)}"




# --- 2. TOOL DEFINITION ---
def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    fake_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=fake_headers, timeout=20)
        if response.status_code == 200:
            return f"The weather in {city} is {response.text.strip()}"
        return "Error: Could not get weather."
    except Exception as e:
        return f"Error: {str(e)}"

available_tools = {
    "get_weather": get_weather,
    "run_command": run_command
}

SYSTEM_PROMPT = """
You are an AI Agent.
You MUST respond with valid JSON that matches this structure:
{
  "step": "plan" | "tool" | "output",
  "content": "string",
  "tool": "tool_name", 
  "input": "tool_input"
}

Available Tools:
- get_weather(city)
- run_command(cmd) :Take a system linux command as string and execute the command on user system and return the output from that command.

Example:
{"step": "plan", "content": "I will check the weather."}
{"step": "tool", "tool": "get_weather", "input": "london"}
"""

print("--- Pydantic Agent Started ---")

message_history = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

user_query = input("Enter your query: ")
message_history.append({"role": "user", "content": user_query})

while True:
    # 3. REQUEST JSON MODE (Standard Groq Method)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        response_format={"type": "json_object"}, 
        messages=message_history
    )
    
    raw_json_str = response.choices[0].message.content
    
    # 4. VALIDATE WITH PYDANTIC (The Safety Net)
    try:
        # This converts the raw string into your Python Class
        parsed_result = StepModel.model_validate_json(raw_json_str)
    except Exception as e:
        print(f"⚠️ JSON Error: {e}")
        continue

    # Save to history as a string (API requires strings)
    message_history.append({"role": "assistant", "content": raw_json_str})

    # 5. USE DOT NOTATION (Since it is now a class)
    step_type = parsed_result.step.lower()

    # --- HANDLER: PLAN ---
    if step_type == "plan":
        print(f"🧠 PLAN: {parsed_result.content}")
        continue

    # --- HANDLER: TOOL ---
    if step_type == "tool":
        tool_name = parsed_result.tool
        tool_in = parsed_result.input
        
        print(f"🛠️ CALLING: {tool_name}('{tool_in}')...")
        
        if tool_name in available_tools:
            tool_output = available_tools[tool_name](tool_in)
        else:
            tool_output = "Error: Tool not found"

        print(f"👀 OBSERVED: {tool_output}")

        # Add observation to history
        obs_json = json.dumps({"step": "observe", "content": tool_output})
        message_history.append({"role": "user", "content": obs_json})
        continue

    # --- HANDLER: OUTPUT ---
    if step_type == "output":
        print(f"🤖 FINAL: {parsed_result.content}")
        break

print("Finished")