import streamlit as st
import sys
from pathlib import Path

# ---------------------------------------------------
# Add Project Root to Python Path
# ---------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

# ---------------------------------------------------
# Import SentinelAI Graph
# ---------------------------------------------------

from graph.langgraph_flow import sentinel_graph

# ---------------------------------------------------
# Page Config
# ---------------------------------------------------

st.set_page_config(
    page_title="SentinelAI",
    page_icon="🛡️",
    layout="wide"
)

# ---------------------------------------------------
# Header
# ---------------------------------------------------

st.title("🛡️ SentinelAI")

st.subheader(
    "Multi-Agent Cyber Security Operations Center"
)

st.markdown("---")

# ---------------------------------------------------
# User Input
# ---------------------------------------------------

incident = st.text_area(
    "Paste Security Logs",
    height=250,
    placeholder="""
Failed login attempt from IP 192.168.1.10
Failed login attempt from IP 192.168.1.10
User admin login failed
"""
)

# ---------------------------------------------------
# Analyze Button
# ---------------------------------------------------

if st.button(
    "Analyze Incident",
    use_container_width=True
):

    if incident.strip() == "":
        st.warning(
            "Please enter logs first."
        )

    else:

        with st.spinner(
            "Initializing SentinelAI..."
        ):

            result = sentinel_graph.invoke(
                {
                    "input_text": incident
                }
            )

        st.success(
            "Analysis Complete."
        )

        st.markdown("---")

        # ---------------------------------------------------
        # Risk Score
        # ---------------------------------------------------

        if "risk_score" in result:

            st.metric(
                "Risk Score",
                f"{result['risk_score']}/100"
            )

        # ---------------------------------------------------
        # Threat Level
        # ---------------------------------------------------

        if "threat" in result:

            st.subheader(
                "Threat Classification"
            )

            st.write(
                result["threat"]
            )

        # ---------------------------------------------------
        # Mitigation
        # ---------------------------------------------------

        if "mitigation" in result:

            st.subheader(
                "Mitigation Recommendations"
            )

            st.write(
                result["mitigation"]
            )

        # ---------------------------------------------------
        # Final Report
        # ---------------------------------------------------

        if "report" in result:

            st.subheader(
                "SOC Incident Report"
            )

            st.markdown(
                result["report"]
            )

            st.download_button(
                label="Download Report",
                data=result["report"],
                file_name="sentinel_report.txt",
                mime="text/plain"
            )