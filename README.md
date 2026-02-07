# LLM-Assisted PRA COREP Reporting Assistant

## 📌 Project Overview

This project is a **LLM-assisted regulatory reporting assistant** designed to help UK banks prepare **PRA COREP returns**. It demonstrates how Large Language Models (LLMs) combined with Retrieval-Augmented Generation (RAG) can assist analysts in interpreting regulatory guidance and mapping it to structured COREP templates.

The system follows an end-to-end pipeline:

User Question → Rule Retrieval → LLM Output → COREP Template → Validation → Audit Log

---

## 🛠️ Technology Stack

- Python 3.10+
- Streamlit (Web Interface)
- Session State Navigation
- JSON-based Audit Logging
- (Future-ready) RAG + LLM architecture

---

## 📂 Project Structure

COREP-LLM-Assistant/
│
├── app.py # Streamlit UI (dark theme + sidebar)
├── corep_backend.py # Business logic + simulated LLM
├── ingest_rules.py # Placeholder for RAG ingestion
├── requirements.txt # Python dependencies
├── pra_rules.txt # Sample PRA text
├── audit/ # Auto-generated audit logs
└── README.md # Project documentation

---

## 🚀 How to Run the Application

### Step 1 — Install dependencies

pip install -r requirements.txt

### Step 2 — (Optional) Prepare rule database

python ingest_rules.py

### Step 3 — Run Streamlit app

streamlit run app.py

Then open in your browser:

http://localhost:8501

---

## 🖥️ Features in the UI

### 🏠 Home

- High-level description of the prototype
- Shows system capabilities

### 📄 Generate COREP

You can:

- Enter a regulatory question
- Describe a reporting scenario
- Click **Generate Report**
- View:
  - Retrieved rules
  - Structured LLM output
  - Validation status
  - COREP template table
  - Saved audit log

### 🗂️ Audit Logs

- View all previously generated reports
- Each entry includes:
  - User question
  - Scenario
  - Retrieved rules
  - LLM output
  - Validation result
  - Timestamp

---

## 🎯 Alignment with Assignment Goals

This prototype demonstrates:

- End-to-end workflow
- Structured regulatory output
- Explainability via audit trail
- Template mapping
- Error checking
- Human-friendly interface

It satisfies the core success criteria of the assignment.

---

## 🔮 Future Enhancements

Possible improvements include:

- Real RAG using Chroma or FAISS
- Live OpenAI GPT integration
- Excel export of COREP tables
- Multi-template support (C01, C02, C03, etc.)
- Advanced validation rules
- Real PRA rule ingestion

---

## 👩‍💻 Author

Manasa P  
Developed for PRA COREP reporting assistant project.
