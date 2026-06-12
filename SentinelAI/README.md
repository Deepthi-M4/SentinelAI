# 🛡️ SentinelAI

AI-Powered Multi-Agent Cyber Security Operations Center built using **LangGraph, LangChain, Ollama, RAG, and Streamlit**.

SentinelAI analyzes security incidents, classifies threats, calculates risk scores, retrieves cybersecurity knowledge, generates mitigation recommendations, and produces professional SOC incident reports through a multi-agent workflow.

---

## 🚀 Features

- 🔍 Log Analysis Agent
- ⚠️ Threat Classification Agent
- 📊 Risk Score Agent
- 📚 RAG Knowledge Retrieval Agent
- 🛠️ Mitigation Recommendation Agent
- 📄 Automated SOC Report Generation
- 🧠 LangGraph Multi-Agent Workflow
- 🤖 Local LLM using Ollama (Qwen 2.5 3B)
- 🌐 Streamlit Dashboard

---

## 🏗️ Architecture

```text
User Input
    ↓
Log Analysis Agent
    ↓
Threat Classification Agent
    ↓
Risk Score Agent
    ↓
RAG Knowledge Agent
    ↓
Mitigation Agent
    ↓
Report Generator
    ↓
SOC Incident Report
```

---

## 🛠️ Tech Stack

- Python
- LangChain
- LangGraph
- Ollama
- Qwen2.5:3B
- Streamlit
- RAG

---

## 📂 Project Structure

```text
SentinelAI/
├── agents/
├── graph/
├── frontend/
├── rag/
├── reports/
├── logs/
├── main.py
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Deepthi-M4/SentinelAI.git
cd SentinelAI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama serve
```

### Pull Model

```bash
ollama pull qwen2.5:3b
```

---

## ▶️ Run Terminal Version

```bash
python3 main.py
```

---

## 🌐 Run Dashboard

```bash
streamlit run frontend/app.py
```

Open:

```text
http://localhost:8501
```

---

## 📌 Sample Input

```text
Failed login attempt from IP 192.168.1.10
Failed login attempt from IP 192.168.1.10
Failed login attempt from IP 192.168.1.10
User admin login failed
```

---

## 📊 Sample Output

```text
Threat Level: HIGH
Risk Score: 87/100

Potential Brute Force Attack Detected

Recommendations:
- Enable MFA
- Apply Account Lockout Policy
- Monitor Suspicious IP Activity
```

---

## 🎯 Key Concepts

- Agentic AI
- Multi-Agent Systems
- Cyber Security Operations (SOC)
- Threat Intelligence
- Incident Response
- Retrieval-Augmented Generation (RAG)
- Local LLM Deployment

---

## 👨‍💻 Author

**M V S Lakshmi Deepthi**

- GitHub: https://github.com/Deepthi-M4
- LinkedIn: https://www.linkedin.com/in/m-v-s-lakshmi-deepthi-b5aaab32a

---

⭐ If you found this project useful, consider starring the repository.