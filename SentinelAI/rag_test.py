from agents.rag_agent import search_kb

print("\n===== RAG AGENT =====")

query = input("Enter security incident: ")

result = search_kb(query)

print("\n===== RAG RESULT =====\n")
print(result)