from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b"
)

def calculate_risk(log_text):

    prompt = f"""
You are a SOC Risk Scoring Engine.

Analyze the security incident.

Incident:
{log_text}

Return ONLY:

Risk Score: X/100

Rules:

0-20 = LOW
21-50 = MEDIUM
51-80 = HIGH
81-100 = CRITICAL
"""

    response = llm.invoke(prompt)

    return response.content