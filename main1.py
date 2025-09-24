from LLM_Orchestration import agent_executor

def main():
    task = "Fetch the latest 3 tech news articles, clean their text, summarize them, and return as a report."
    result = agent_executor(task)
    print("\n Final Output:\n", result)

#if __name__ == "__main__":
main()