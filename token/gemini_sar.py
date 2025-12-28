from google import genai

client = genai.Client(
    api_key="AIzaSyDiYiEgQveel-xK_-fFFBOe_g_VSEXFRxY"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",contents="explain working of ai"
)
print(response.text)