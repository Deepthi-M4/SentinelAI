from agents.log_agent import analyze_logs

print("\n===== LOG ANALYZER =====")

log_text = input("Enter log message: ")

result = analyze_logs(log_text)

print("\n===== RESULT =====\n")
print(result)