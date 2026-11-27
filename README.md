# 🧠 Personal AI Knowledge Assistant

An AI-powered document question-answering application built using Python, Streamlit, Retrieval-Augmented Generation (RAG), and Google Gemini.

## 🚀 Project Overview

The Personal AI Knowledge Assistant allows users to upload PDF documents and ask questions based on their content. It retrieves relevant information from uploaded documents and generates contextual answers using Google Gemini.

## ✨ Features

- PDF document upload and processing.
- Automatic text extraction.
- Text chunking with overlapping sections.
- Semantic search using Sentence Transformers.
- Vector similarity search using NumPy.
- AI-powered answers using Google Gemini.
- Retrieved source references with page numbers.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Sentence Transformers
- NumPy
- PyMuPDF
- Retrieval-Augmented Generation (RAG)

## 📂 Project Structure

```text
personal-ai-knowledge-assistant1/
│
├── app.py
├── document_processor.py
├── rag_pipeline.py
├── memory.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/Reddysaikumar45/personal-ai-knowledge-assistant1.git
```

2. Open the project folder:

```bash
cd personal-ai-knowledge-assistant1
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it:

```bash
source venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Configure your Gemini API key in `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your_api_key"
```

7. Run the application:

```bash
streamlit run app.py
```

## 🔐 Security

Never upload API keys, passwords, or secret credentials to GitHub.

## 👨‍💻 Author

Reddy Sai Kumar

GitHub: [@Reddysaikumar45](https://github.com/Reddysaikumar45)
