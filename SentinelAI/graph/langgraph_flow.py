from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.log_agent import analyze_logs
from agents.threat_classifier import classify_threat
from agents.rag_agent import search_kb
from agents.mitigation_agent import generate_mitigation
from agents.report_agent import generate_report
from agents.risk_agent import calculate_risk


# =====================================
# STATE
# =====================================

class AgentState(TypedDict):
    input_text: str
    analysis: str
    threat: str
    risk: str
    rag: str
    mitigation: str
    report: str


# =====================================
# LOG ANALYZER AGENT
# =====================================

def log_node(state):

    analysis = analyze_logs(
        state["input_text"]
    )

    return {
        "analysis": analysis
    }


# =====================================
# THREAT CLASSIFIER AGENT
# =====================================

def threat_node(state):

    threat = classify_threat(
        state["analysis"]
    )

    return {
        "threat": threat
    }


# =====================================
# RISK SCORE AGENT
# =====================================

def risk_node(state):

    risk = calculate_risk(
        state["analysis"]
    )

    return {
        "risk": risk
    }


# =====================================
# RAG KNOWLEDGE AGENT
# =====================================

def rag_node(state):

    rag = search_kb(
        state["analysis"]
    )

    return {
        "rag": rag
    }


# =====================================
# MITIGATION AGENT
# =====================================

def mitigation_node(state):

    combined = f"""
Threat Classification:
{state["threat"]}

Risk Score:
{state["risk"]}

Knowledge Base:
{state["rag"]}
"""

    mitigation = generate_mitigation(
        combined
    )

    return {
        "mitigation": mitigation
    }


# =====================================
# REPORT AGENT
# =====================================

def report_node(state):

    combined = f"""
LOG ANALYSIS:
{state["analysis"]}

THREAT CLASSIFICATION:
{state["threat"]}

RISK SCORE:
{state["risk"]}

RAG KNOWLEDGE:
{state["rag"]}

MITIGATION:
{state["mitigation"]}
"""

    report = generate_report(
        combined
    )

    return {
        "report": report
    }


# =====================================
# BUILD GRAPH
# =====================================

graph = StateGraph(
    AgentState
)

graph.add_node(
    "log_agent",
    log_node
)

graph.add_node(
    "threat_agent",
    threat_node
)

graph.add_node(
    "risk_agent",
    risk_node
)

graph.add_node(
    "rag_agent",
    rag_node
)

graph.add_node(
    "mitigation_agent",
    mitigation_node
)

graph.add_node(
    "report_agent",
    report_node
)

graph.set_entry_point(
    "log_agent"
)

graph.add_edge(
    "log_agent",
    "threat_agent"
)

graph.add_edge(
    "threat_agent",
    "risk_agent"
)

graph.add_edge(
    "risk_agent",
    "rag_agent"
)

graph.add_edge(
    "rag_agent",
    "mitigation_agent"
)

graph.add_edge(
    "mitigation_agent",
    "report_agent"
)

graph.add_edge(
    "report_agent",
    END
)

sentinel_graph = graph.compile()