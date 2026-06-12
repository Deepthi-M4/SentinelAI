from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b"
)

def classify_threat(log_text):

    prompt = f"""
You are a cybersecurity SOC analyst.

Classify the threat severity.

Severity Levels:
- LOW
- MEDIUM
- HIGH
- CRITICAL

Log:
{log_text}

Return:

Threat Level:
Reason:
"""

    response = llm.invoke(prompt)

    return response.content