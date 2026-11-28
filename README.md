# 🔬 Agentic AI Research Assistant

An AI-powered research assistant that searches the web, analyzes information, and generates structured research reports using multiple AI agents.

## 🚀 Live Demo

**[Try the Application](https://agentic-ai-research-assistant-9ugrkcdisndbestrxlehir.streamlit.app/)**

## ✨ Features

- Automated web research based on user queries
- Multi-agent workflow using LangGraph
- AI-powered research analysis
- Structured report generation
- Source links included in research results
- FastAPI backend
- Interactive Streamlit frontend

## 🏗️ Architecture

The application follows a multi-agent architecture:

1. **Researcher Agent:** Searches the web and collects relevant information.
2. **Analyst Agent:** Analyzes findings and identifies key insights.
3. **Writer Agent:** Generates a structured research report.

**Workflow:**

User Query → Researcher → Analyst → Writer → Final Report

## 🛠️ Tech Stack

- Python
- LangGraph
- LangChain
- Groq LLM
- FastAPI
- Streamlit
- DuckDuckGo Search
- Git & GitHub
- Render
- Streamlit Community Cloud

## 📁 Project Structure

```text
agentc-ai-research-assistant/
│
├── agents/
│   ├── researcher.py
│   ├── analyst.py
│   └── writer.py
│
├── tools/
│   └── web_search.py
│
├── tests/
│   ├── test_researcher.py
│   ├── test_analyst.py
│   └── test_writer.py
│
├── api.py
├── workflow.py
├── app.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/vemulapatiharika/Agentic-AI-Research-Assistant.git
cd Agentic-AI-Research-Assistant
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment**

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure environment variables**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Never upload your `.env` file or API key to GitHub.

**6. Start the FastAPI backend**

```bash
uvicorn api:app --reload
```

**7. Start the Streamlit frontend**

Open another terminal and run:

```bash
streamlit run app.py
```

## 🌐 Deployment

- Frontend: Streamlit Community Cloud
- Backend: Render

## 🎯 Project Objective

To demonstrate how multiple AI agents can collaborate through an orchestrated workflow to perform web research, analyze information, and generate structured reports.

## 👩‍💻 Author

**Harika Vemulapati**

[GitHub](https://github.com/vemulapatiharika)
