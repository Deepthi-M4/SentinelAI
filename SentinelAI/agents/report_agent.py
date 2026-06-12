from langchain_ollama import ChatOllama
from datetime import datetime
from pathlib import Path


llm = ChatOllama(
    model="qwen2.5:3b"
)


def generate_report(combined_report):

    incident_id = datetime.now().strftime(
        "INC-%Y%m%d-%H%M%S"
    )

    prompt = f"""
You are a SOC Incident Report Generator.

Incident ID:
{incident_id}

Incident Data:
{combined_report}

Generate:

1. Executive Summary
2. Threat Level
3. Indicators of Compromise
4. Recommended Actions
5. Incident Status
6. Final Conclusion
"""

    response = llm.invoke(prompt)

    report_text = response.content

    Path(
        "reports/generated"
    ).mkdir(
        parents=True,
        exist_ok=True
    )

    filename = (
        f"reports/generated/{incident_id}.txt"
    )

    with open(
        filename,
        "w"
    ) as f:

        f.write(report_text)

    print(
        f"\n[+] Report Saved: {filename}"
    )

    return report_text