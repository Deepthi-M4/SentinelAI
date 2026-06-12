from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b"
)

def analyze_logs(log_data):

    prompt = f"""
    Analyze the following security logs.

    Detect:
    - failed login attempts
    - suspicious activities
    - possible attacks

    Logs:
    {log_data}
    """

    response = llm.invoke(prompt)

    return response.content