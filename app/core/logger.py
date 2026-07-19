from datetime import datetime

def log_tool(tool, prompt):
    print(f"[{datetime.now()}] TOOL={tool} PROMPT={prompt}")
