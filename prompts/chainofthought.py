from dotenv import load_dotenv
from openai import OpenAI
#few shot sre related with given example prompts
import json
load_dotenv()

client = OpenAI(
    api_key="AIzaSyBxxH_yMGOqwdnOiLUnJNhzRJ7ZkLZueZ4",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai"

)

#few shot shot promptinh
SYSTEM_PROMPT ="""
        your an expert ai assitant in resolving  user queris using chain of thought
        you work on start , plan and output steps
        you need  to first plan what needs to be done the plan can be multiple steps
        once you think enough plan has been done, finally you can give an output

        Rules:
         
         -only run one step at a time
         -the sequence of steps is start (where user gives an input)plan (that can multpw times)
         and finally output

         output json format:
         {"step" : "start" | "plan"|"output"|"string"}

         example:
            {"step": "PLAN", "content": "Seems like user is interested in math problem"}
            {"step": "PLAN", "content": "looking at the problem, we should solve this using BODMAS method"}
            {"step": "PLAN", "content": "Yes, The BODMAS is correct thing to be done here"}
            {"step": "PLAN", "content": "first we must multiply 3 * 5 which is 15"}
            {"step": "PLAN", "content": "Now the new equation is 2 + 15 / 10"}
            {"step": "PLAN", "content": "We must perform divide that is 15 / 10 = 1.5"}
            {"step": "PLAN", "content": "Now the new equation is 2 + 1.5"}
            {"step": "PLAN", "content": "Now finally lets perform the add 3.5"}
            {"step": "PLAN", "content": "Great, we have solved and finally left with 3.5"}
            {"step": "OUTPUT", "content": "3.5"}

"""
print("?n?sdds?D?D????")
message_history = [
    {"role":"system","content": SYSTEM_PROMPT},
    
]
user_query = input("Enter your query: ")
message_history.append({"role":"user","content" : user_query})

while True:
    response = client.chat.completions.create(
    model= "gemini-2.5-flash",
    response_format={"type":"json_object"},
    messages = message_history
    )
     
    raw_result = (response.choices[0].message.content)
    message_history.append({"role":"assistant","content": raw_result})  
    parsed_result = json.loads(raw_result)

    if parsed_result.get("step") =="start":
        print("start",parsed_result.get("content"))
        continue
    if parsed_result.get("step") =="plan":
        print("plan",parsed_result.get("content"))
        continue
    if parsed_result.get("step") =="output":
        print("output",parsed_result.get("content"))
        break
print("Finished")

