
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def write_report(query: str, findings: str, analysis: str) -> str:
    """Generate a final research report using research and analysis."""

    if not query.strip():
        raise ValueError("Research query cannot be empty.")

    if not findings.strip():
        raise ValueError("Research findings cannot be empty.")

    if not analysis.strip():
        raise ValueError("Research analysis cannot be empty.")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")

    model = ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        api_key=api_key,
        temperature=0.3,
    )

    prompt = f"""
You are the Writer Agent in a multi-agent AI research system.

Your task is to create a clear, professional research report.

RESEARCH QUESTION:
{query}

RESEARCH FINDINGS:
{findings}

ANALYST OUTPUT:
{analysis}

Create the report using these sections:

1. EXECUTIVE SUMMARY
Summarize the research question and the most important findings.

2. KEY FINDINGS
Present the important findings in a structured format.

3. ANALYSIS AND INSIGHTS
Explain the patterns and insights identified by the Analyst Agent.

4. EVIDENCE AND LIMITATIONS
Clearly distinguish supported facts from assumptions and uncertainties.

5. RECOMMENDATIONS
Provide practical recommendations based on the supplied evidence.

6. CONCLUSION
Summarize the overall research outcome.

IMPORTANT:
- Use only the supplied research findings and analysis.
- Do not invent facts, statistics, or citations.
- Preserve important limitations and uncertainties.
- Write in professional, readable Markdown.
"""

    response = model.invoke(prompt)

    return response.content
