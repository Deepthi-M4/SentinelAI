from agents.mitigation_agent import generate_mitigation

print("\n===== MITIGATION AGENT =====")

threat = input("Enter threat description: ")

result = generate_mitigation(threat)

print("\n===== RESULT =====\n")
print(result)