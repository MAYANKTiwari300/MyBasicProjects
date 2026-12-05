import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") #here we are loading the API key from the .env file because we don't want to hardcode it in the code for security reasons.

print("API key loaded:", bool(api_key)) #here we are printing whether the API key was successfully loaded or not. If the API key is loaded, it will print True, otherwise False.

client = genai.Client(api_key=api_key) # here we are creating a client object to interact with the Gemini API using the loaded API key because we need to authenticate our requests to the API.

print("Sending request to Gemini...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Say Hello Mayank!"
)

print("Response received!")
print(response.text)