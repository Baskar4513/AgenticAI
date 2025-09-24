import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("HF_API_KEY")
print(API_KEY)

API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
headers = {"Authorization": f"Bearer {API_KEY}"}

payload = {"inputs": "The Eiffel Tower is in Paris."}
response = requests.post(API_URL, headers=headers, json=payload)

print("Status:", response.status_code)
print("Response:", response.text)

