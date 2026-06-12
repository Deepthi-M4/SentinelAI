from graph.langgraph_flow import sentinel_graph

print("\n====================================")
print("         SentinelAI SOC")
print("====================================")

print("\nPaste logs below.")
print("Type END when finished.\n")

logs = []

while True:

    line = input()

    if line.strip().upper() == "END":
        break

    logs.append(line)

incident = "\n".join(logs)

print("\nInitializing SentinelAI...\n")

result = sentinel_graph.invoke(
    {
        "input_text": incident
    }
)

print("Analysis Complete.")
print("Generating Incident Report...\n")

print("=" * 80)
print("FINAL SOC INCIDENT REPORT")
print("=" * 80)
print()

print(
    result["report"]
)

print("\n" + "=" * 80)
print("Report archived successfully.")
print("=" * 80)