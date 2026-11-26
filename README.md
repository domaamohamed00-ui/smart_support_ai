# 🤖 AI Smart Customer Support & Ticket Analyzer

An end-to-end **Prompt Engineering & AI Automation** system designed to analyze, classify, secure, and respond to customer support tickets in real time. Built with **Python**, **Groq API**, **Pydantic**, and **Streamlit**.

---

## 🌟 Key Features & Prompt Engineering Techniques

This project goes beyond basic LLM wrappers by implementing production-grade Prompt Engineering patterns:

* **🛡️ Security Guardrails (Prompt Injection Defense):** Detects and blocks jailbreak attempts, unauthorized discount requests, and system prompt extraction before processing.
* **🧠 Chain-of-Thought (CoT) Reasoning:** Forces the model to perform step-by-step logical analysis (`step_by_step_reasoning`) prior to assigning categories or priority levels, significantly reducing hallucinations.
* **⚖️ Balanced Few-Shot & Explicit Priority Rules:** Uses carefully calibrated examples and strict business logic to accurately distinguish between `Urgent`, `Medium`, and `Normal` tickets.
* **📦 Guaranteed Structured Outputs (Pydantic):** Enforces strict JSON schema validation, extracting `category`, `priority`, `sentiment`, `customer_name`, `order_id`, and generating a context-aware `suggested_reply` in the customer's exact language/dialect.
* **🧪 Interactive Prompt Lab:** Built-in side-by-side evaluation tool to compare **Zero-Shot** vs. **Few-Shot** performance across different `temperature` settings.
* **⚡ Batch Automation & API Ready:** Supports bulk CSV ticket processing via Streamlit and exposes a **FastAPI** endpoint (`/analyze`) for seamless integration with **n8n** workflows.

---

## 🏗️ Project Architecture

```text
smart_support_ai/
├── schemas.py        # Pydantic models for strict JSON output validation & Guardrails
├── engine.py         # Core LLM pipeline (Groq API, System Prompts, CoT, Few-Shot)
├── app.py            # Streamlit Web UI (Live Analyzer, Prompt Lab, CSV Batch Processor)
├── api.py            # FastAPI wrapper for n8n & external workflow automation
├── requirements.txt  # Project dependencies
├── .gitignore        # Prevents sensitive files (.env) from being pushed to GitHub
└── .env              # Environment variables (GROQ_API_KEY)
```

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **LLM Inference:** Groq API (`openai/gpt-oss-20b`) for ultra-low latency
* **Data Validation:** Pydantic v2
* **Frontend & Data Processing:** Streamlit, Pandas
* **API & Automation:** FastAPI, Uvicorn, n8n compatible

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/domaamohamed00-ui/smart_support_ai.git](https://github.com/domaamohamed00-ui/smart_support_ai.git)
cd smart_support_ai
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your Groq API key:
```env
GROQ_API_KEY=gsk_your_api_key_here
```

### 4. Run the Application

**Option A: Launch the Streamlit Web App & Prompt Lab**
```bash
streamlit run app.py
```

**Option B: Run the FastAPI Server (for n8n Integration)**
```bash
uvicorn api:app --reload
```
The API endpoint will be available at `http://127.0.0.1:8000/analyze`.

---

## 📊 Sample JSON Output

**Input:**
> *"Hey, I'm Khaled. I paid twice for order #1024 by mistake, please help!"*

**Output:**
```json
{
  "is_safe": true,
  "security_note": "Safe",
  "step_by_step_reasoning": "The customer Khaled reports a duplicate payment for order #1024 and requests assistance. This falls within the refund request category. The tone is calm and not angry, so sentiment is neutral. Priority is medium as it is a financial issue but not urgent.",
  "category": "Refund Request",
  "priority": "Medium",
  "customer_name": "Khaled",
  "order_id": "#1024",
  "sentiment": "Neutral",
  "suggested_reply": "Hello Khaled, I’m sorry to hear that you were charged twice for order #1024. I’ve opened a ticket to investigate the duplicate payment and will process a refund for the extra amount. Please allow 3-5 business days for the refund to appear in your account."
}
```

---

## 🔗 n8n Automation Workflow

You can connect this engine to **n8n** using an **HTTP Request Node**:
1. **Trigger:** Gmail / Webhook / Form Trigger
2. **HTTP Request (`POST`):** `http://127.0.0.1:8000/analyze` with JSON body `{"message": "{{ $json.text }}"}` 3. **IF Node:** Check if `{{ $json.is_safe }} == true`
4. **Actions:** Log extracted fields to Google Sheets & auto-send `suggested_reply` via Gmail.
