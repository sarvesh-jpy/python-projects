from dotenv import load_dotenv
from openai import OpenAI
#few shot sre related with given example prompts

load_dotenv()

client = OpenAI(
    api_key="AIzaSyDiYiEgQveel-xK_-fFFBOe_g_VSEXFRxY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai"

)

#few shot shot promptinh
SYSTEM_PROMPT ="""you should only answers to coding related topics
exmaple : like i want to print hello world in python

rule: 
-strictly follow the output in json formatlike
output format
{{
"code" : 'string"}}                                         







"""

response = client.chat.completions.create(
    model= "gemini-2.5-flash",
    messages=[
        {"role":"system","content": SYSTEM_PROMPT},
        {"role":"user","content" : "can u explain a + b w"}

    ]
)
print(response.choices[0].message.content)