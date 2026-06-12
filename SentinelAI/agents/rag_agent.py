from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b"
)

def search_kb(log_text):

    with open(
        "rag/security_kb.txt",
        "r"
    ) as f:

        kb = f.read()

    prompt = f"""
You are a cybersecurity expert.

Knowledge Base:

{kb}

Current Incident:

{log_text}

Tasks:

1. Find similar cases.
2. Explain similarities.
3. Recommend mitigations.

Output:

Similar Case:
Reason:
Recommendations:
"""

    response = llm.invoke(prompt)

    return response.content