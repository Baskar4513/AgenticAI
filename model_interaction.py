import os
from msilib.schema import AppId

from dotenv import load_dotenv
import requests

load_dotenv()

API_TOKEN = os.getenv('HF_API_KEY')
API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
HEADERS = {"Authorization": f"Bearer {API_TOKEN}"}

def summarize(text):
    if not text:
        return ""
    text = text[:20]
    payload = {
        "inputs" : f"Please summarize the following text: {text}",
        "parameters": {
            "max_length": 30,  # force short output
            "min_length": 20
        }
    }

    response = requests.post(API_URL, json = payload, headers = HEADERS)

    if response.status_code == 200:
        return response.json()[0]['summary_text']
    else:
        print("Error:", response.status_code, response.text)
        return ""
