# Pharma Chat Analytics – RAG-Based Intelligence System

A complete **enterprise-style analytics platform** that converts raw WhatsApp / chat conversations into **structured insights, issue clusters, dashboards, and Q&A** using **RAG + LLMs**.

This project simulates how pharma companies analyze:

* product launch feedback
* quality issues
* competitor activity
* field-force behavior
* operational bottlenecks

---

## 🚀 What This System Does

### Input

* Unstructured chat text (WhatsApp exports, Slack logs, notes)

### Output

* Intelligent Q&A over chat history
* Structured issue extraction (JSON / CSV)
* Product-wise analytics
* Competitor intelligence
* Field performance metrics
* Visualization-ready datasets

---

## 🧠 Core Architecture

```
Raw Chat Files
      ↓
LlamaIndex
  • parsing
  • chunking
  • embedding
      ↓
Vector Database (Qdrant)
      ↓
Semantic Retrieval (RAG)
      ↓
LLM Reasoning (Ollama)
      ↓
Structured Insights + Q&A
```

---

## 🧱 Technology Stack

### LLM & RAG

* **LlamaIndex** – ingestion, chunking, retrieval
* **Ollama** – local LLM runtime
* **Sentence Transformers** – embeddings

### Vector Database

* **Qdrant** (local Docker)

### Models Used

| Layer         | Model              |
| ------------- | ------------------ |
| Embeddings    | `all-MiniLM-L6-v2` |
| LLM (default) | `qwen2.5:3b`       |
| Alternative   | `llama3.1:8b`      |

---


## ⚙️ Setup Instructions

### ✅ Prerequisites

* Python **3.10 – 3.11** (recommended)
* Docker
* macOS / Linux / Windows

---

## 1️⃣ Create virtual environment

```bash
python3.11 -m venv venv
source venv/bin/activate
```

---

## 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```
---

## 3️⃣ Start Qdrant Vector DB

```bash
docker run -p 6333:6333 qdrant/qdrant
```

Verify:

```
http://localhost:6333/dashboard
```

---

## 4️⃣ Install & start Ollama

```bash
brew install ollama
ollama serve
```

Pull a model:

```bash
ollama pull qwen2.5:3b
```



## 📥 Ingest Chat Data

Place your chat file inside:

```
data/chat.txt
```

Then run:

```bash
python ingest.py
```

This step:

* reads documents
* chunks text
* generates embeddings
* stores vectors in Qdrant

---

## 💬 Ask Questions (RAG Q&A)

```bash
python query.py
```

Example questions:

```
Why did BronchoZip face resistance?
```

```
What quality issues were reported?
```

```
Which competitors affected the launch?
```

```
Who were the top and bottom performers?
```

---

## 🧠 What Happens Internally

```
Question
  ↓
Query embedding
  ↓
Vector similarity search
  ↓
Relevant chat chunks retrieved
  ↓
LLM receives grounded context
  ↓
Factual answer generated
```

---



**End of README**
