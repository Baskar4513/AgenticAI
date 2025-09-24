import os
import requests
import json
from dotenv import load_dotenv
from model_interaction import summarize
from Fetch_articles import get_articles
from clean_text import clean_text

load_dotenv()

HF_API_KEY = os.getenv('HF_API_KEY')
HF_model = "google/flan-t5-small"
API_URL = f"https://api-inference.huggingface.co/models/{HF_model}"
HEADERS = {"Authorization":f"Bearer {HF_API_KEY}"}

Tools = {
    "fetch_articles" : get_articles,
    "clean_text" : clean_text,
    "summarize" : summarize
}

def hf_call(prompt:str) -> str:
    payload = {"inputs": prompt, "parameters":{"max_new_tokens":200}}
    response = requests.post(API_URL, json = payload, headers = HEADERS)
    if response.status_code == 200:
        return response.json()[0]["generated_text"]
    else:
        return f"Error:{response.status_code}"

def agent_executor(task:str):
    memory =[]
    step_prompt = f"""
    You are an AI agent. You have access to these tools:
    
    {list(Tools.keys())}
    
    your task : {task}
    
    Always respond in this JSON format:
    {{
      "action": "tool_name",
      "input": "input text for the tool"
    }}
    If the task is complete, return:
    {{
      "action": "done",
      "result": "final result"
    }}
    """
    while True:
        response = hf_call(step_prompt + "\nMemory:\n" + str(memory))
        print("\n Agent Response:", response)

        try:
            response_json = json.loads(response)
            action = response_json.get("action")
            tool_input = response_json.get("input", "")
        except Exception:
            return "Agent response parsing failed"

        if action == "done":
            return response_json.get("result")

        if action in Tools:
            try:
                result = Tools[action](tool_input if tool_input else None)
            except TypeError:
                result = Tools[action]()
            memory.append({action: result})
            step_prompt += f"\nTool {action} returned: {result}"
        else:
            return f"Unknown tool: {action}"


