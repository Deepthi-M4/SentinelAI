from agents.report_agent import generate_report

print("\n===== REPORT AGENT =====")

incident = input("Enter incident details: ")

result = generate_report(incident)

print("\n===== REPORT =====\n")
print(result)