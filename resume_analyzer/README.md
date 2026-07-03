# AI-Powered Agentic Resume Analyzer

A comprehensive, production-ready web application built with Streamlit and LangGraph. The application provides intelligent resume analysis, ATS scoring, skill gap detection, and personalized career coaching through a multi-agent AI system.

## Features

- **Document Parsing**: Extract text from PDF, DOCX, and TXT files.
- **ATS Scoring Engine**: Calculate ATS scores based on keyword matching, skills, experience, and format.
- **Skill Gap Analysis**: Compare resumes against job descriptions to identify missing and recommended skills.
- **Resume Quality Check**: Grammar, formatting, readability, and section-wise analysis.
- **Resume Improvement**: AI-generated suggestions for rewriting summaries and experience descriptions.
- **RAG-based Chatbot**: Ask questions about your resume or the job description (backed by FAISS vector store).
- **Multi-Agent System**: Utilizes LangGraph supervisor to route requests to specialized AI agents (ATS Agent, Skill Agent, Improvement Agent, Career Coach).
- **ML Shortlisting Predictor**: Predict shortlisting probability using a Random Forest Classifier.

## Setup Instructions

1. **Clone or Navigate to the Directory**
   Ensure you are in the `resume_analyzer` directory.

2. **Create a Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download NLP Models**
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Environment Variables**
   Copy `.env.example` to `.env` and fill in your API keys (e.g., `GEMINI_API_KEY`).

6. **Run the Application**
   ```bash
   streamlit run app.py
   ```

## Architecture

- **Frontend**: Streamlit
- **Backend/AI Framework**: LangChain, LangGraph, Google Gemini API
- **NLP & Document Parsing**: PyPDF2, python-docx, pdfplumber, spaCy, NLTK
- **Vector Store**: FAISS
- **Machine Learning**: scikit-learn
