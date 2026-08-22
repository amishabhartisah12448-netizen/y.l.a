# ⚖️ Your Legal Advisor (Y.L.A.)

### AI-Powered Legal Information & Citizen Assistance Platform for India

**Your Legal Advisor (Y.L.A.)** is an AI-powered application designed to make legal information and public resources more accessible to citizens.

The platform combines **Retrieval-Augmented Generation (RAG)**, **LLMs**, and an **agentic workflow** to help users understand legal information, government schemes, RTI-related information, notices, and other citizen-centric queries through a simple conversational interface.

> 🚀 **Live Application:** https://your-legal-advisor.streamlit.app
> 💻 **Repository:** https://github.com/anant4136/Y.L.A

---

## 🌟 Overview

Understanding legal procedures, government schemes, official notices, and citizen rights can often be difficult because information is spread across multiple documents and written in complex language.

**Y.L.A. aims to simplify this experience.**

Instead of requiring users to manually search through large amounts of information, the system uses an AI-powered retrieval pipeline to identify relevant information from its knowledge base and generate contextual responses.

The application is designed around the idea of a **digital legal and citizen assistance platform** that can:

* ⚖️ Answer legal and law-related questions
* 🏛️ Provide information about government schemes
* 📄 Explain notices and official documents
* 📝 Assist with document generation
* 🔎 Retrieve relevant information using vector search
* 🤖 Route user queries through specialized application modules

---

# ✨ Key Features

## 🤖 AI-Powered Legal Assistant

Ask questions in natural language and receive contextual responses generated using an LLM combined with relevant information retrieved from the application's knowledge base.

---

## 🔎 Retrieval-Augmented Generation (RAG)

Y.L.A. uses a **vector database** to retrieve relevant information before generating a response.

This helps the system ground responses in the available knowledge base instead of relying entirely on the language model.

**Pipeline:**

```text
User Query
    │
    ▼
Query Classification
    │
    ▼
Relevant Knowledge Retrieval
    │
    ▼
Context Selection
    │
    ▼
LLM Generation
    │
    ▼
Final Response
```

---

## 🏛️ Government Scheme Information

The platform can be extended with information about Indian government schemes to help users understand:

* Scheme eligibility
* Benefits
* Required documents
* Application procedures
* Relevant authorities

The RAG architecture allows new scheme information to be added to the knowledge base without redesigning the complete application.

---

## 📄 Notice Explainer

Official notices and government documents can often be difficult to understand.

The **Notice Explainer** module is designed to simplify complex notices and present their meaning in a more understandable format.

---

## 📝 Document Generation

Y.L.A. includes document generation capabilities for producing structured outputs based on user requirements.

Generated documents can be processed and formatted for easier use.

---

## 🧠 Agentic Query Handling

Instead of treating every query identically, the application contains modules for handling different types of requests.

The workflow includes components for:

* Query classification
* Action planning
* Knowledge retrieval
* LLM interaction
* Notice explanation
* Document generation

This modular architecture makes the system easier to extend with additional specialized agents or tools.

---

# 🏗️ Architecture

```text
                    ┌─────────────────┐
                    │      USER       │
                    └────────┬────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │    Streamlit UI     │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │ Query Classification│
                  └──────────┬──────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
        ┌──────────┐   ┌────────────┐  ┌─────────────┐
        │   RAG    │   │   Notice   │  │  Document   │
        │ Pipeline │   │  Explainer │  │  Generator  │
        └────┬─────┘   └────────────┘  └─────────────┘
             │
             ▼
      ┌───────────────┐
      │   ChromaDB    │
      │ Vector Store  │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │ Relevant Docs │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │   Groq LLM    │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │ Final Response│
      └───────────────┘
```

---

# 🛠️ Tech Stack

| Technology               | Purpose                         |
| ------------------------ | ------------------------------- |
| 🐍 Python                | Core application logic          |
| 🎈 Streamlit             | Interactive web interface       |
| 🧠 Groq                  | LLM inference                   |
| 🔎 ChromaDB              | Vector database                 |
| 🤗 Sentence Transformers | Text embeddings                 |
| 🔥 Transformers          | NLP and model support           |
| 📄 PyPDF                 | PDF processing                  |
| 📚 PyMuPDF               | Document extraction             |
| 📝 ReportLab             | Document/PDF generation         |
| 🔐 Python Dotenv         | Environment variable management |

---

# 📂 Project Structure

```text
Y.L.A/
│
├── app.py                         # Main Streamlit application
├── requirements.txt               # Python dependencies
├── .gitignore
│
├── core/
│   ├── __init__.py
│   │
│   ├── action_planner.py          # Plans the appropriate action
│   ├── classifier.py              # Classifies user queries
│   ├── doc_generator.py           # Document generation logic
│   ├── llm.py                     # LLM integration
│   ├── notice_explainer.py        # Notice explanation logic
│   ├── rag.py                     # Retrieval-Augmented Generation pipeline
│   └── scheme/                    # Government scheme-related functionality
│
└── ...                            # Knowledge/data and supporting files
```

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/anant4136/Y.L.A.git
cd Y.L.A
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The project includes dependencies such as Streamlit, ChromaDB, Sentence Transformers, Groq, PDF-processing libraries, and related packages.

---

## 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ Never commit your `.env` file or API keys to GitHub.

---

## 5. Run the Application

```bash
streamlit run app.py
```

If the `streamlit` command is not recognized, use:

```bash
python -m streamlit run app.py
```

The application should start locally in your browser.

---

# 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

### Live Demo

**👉 https://your-legal-advisor.streamlit.app**

---

# 🧠 How the RAG Pipeline Works

Y.L.A. follows a Retrieval-Augmented Generation workflow.

### Step 1 — User Query

The user submits a question through the Streamlit interface.

```text
"What government schemes am I eligible for?"
```

### Step 2 — Query Classification

The system analyzes the query to determine the appropriate handling strategy.

Possible categories may include:

* Legal information
* Government schemes
* Notices
* RTI-related queries
* Document generation
* General assistance

### Step 3 — Information Retrieval

Relevant information is searched from the vector database.

```text
Query
  ↓
Embedding Generation
  ↓
Vector Similarity Search
  ↓
Relevant Documents
```

### Step 4 — Context Construction

The retrieved information is prepared as contextual input for the language model.

### Step 5 — AI Response Generation

The LLM generates a natural-language response based on:

* The user's question
* Retrieved context
* Application instructions

---

# 🎯 Example Use Cases

### ⚖️ Legal Information

> **User:** What are my basic rights as an Indian citizen?

The system retrieves relevant information and generates an understandable response.

---

### 🏛️ Government Schemes

> **User:** Are there any government schemes for students?

The application can retrieve relevant scheme information from its knowledge base.

---

### 📄 Notice Explanation

> **User:** Explain this notice in simple language.

The Notice Explainer module processes and simplifies the information.

---

### 📝 Document Assistance

> **User:** Help me generate a formal application.

The Document Generator can create structured content based on the user's requirements.

---

# 🔮 Future Improvements

Y.L.A. is designed to be modular and extensible. Potential future improvements include:

* [ ] Integration of a comprehensive database of Indian government schemes
* [ ] Expanded constitutional and legal knowledge base
* [ ] RTI application assistance
* [ ] Multilingual support for Indian languages
* [ ] Voice-based interaction
* [ ] Legal document summarization
* [ ] Source citations in generated responses
* [ ] User authentication and conversation history
* [ ] Government portal integrations
* [ ] Advanced eligibility matching for government schemes
* [ ] Real-time legal and policy updates
* [ ] Improved agent orchestration
* [ ] Evaluation pipeline for RAG response quality

---

# ⚠️ Disclaimer

**Y.L.A. is an informational AI assistant and does not provide professional legal advice.**

The responses generated by the application are intended to help users understand legal, governmental, and public information in a more accessible way.

Users should consult a qualified legal professional or the appropriate government authority for advice regarding specific legal matters.

---

# 🤝 Contributing

Contributions, ideas, and improvements are welcome.

To contribute:

```bash
# Fork the repository

git clone https://github.com/YOUR_USERNAME/Y.L.A.git

# Create a new branch

git checkout -b feature/your-feature

# Make your changes

# Commit

git commit -m "Add your feature"

# Push

git push origin feature/your-feature
```

Then open a Pull Request.

---

# 👨‍💻 Author

**Anant Singh Bisht**

Built as an AI-powered legal and citizen assistance platform using **RAG, LLMs, ChromaDB, Groq, and Streamlit**.

---

## ⭐ If You Find This Project Interesting

Consider giving the repository a **star** ⭐

It helps support the project and makes it easier for others to discover it.

---

<div align="center">

### ⚖️ Your Legal Advisor

**Making legal and public information more accessible through AI.**

[🚀 Live Demo](https://your-legal-advisor.streamlit.app) · [💻 GitHub Repository](https://github.com/anant4136/Y.L.A)

</div>
