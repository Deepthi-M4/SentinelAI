from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b"
)

def generate_mitigation(threat_report):

    prompt = f"""
You are a cybersecurity incident response expert.

Based on the threat report below, provide:

1. Threat Summary
2. Immediate Actions
3. Long-Term Recommendations

Threat Report:
{threat_report}
"""

    response = llm.invoke(prompt)

    return response.content