from agents.threat_classifier import classify_threat

print("\n===== THREAT CLASSIFIER =====")

incident = input("Enter incident description: ")

result = classify_threat(incident)

print("\n===== RESULT =====\n")
print(result)