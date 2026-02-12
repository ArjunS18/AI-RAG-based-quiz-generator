# AWS Certification Quiz Agent

## Problem Statement

This project is an **AWS Certification Exam Preparation Quiz Generator**.  
It allows users to upload study materials (PDFs or Markdown files) containing AWS concepts or sample test questions. The application then automatically generates quizzes based on the uploaded content, helping users to prepare for AWS certification exams efficiently.  

The system supports multiple-choice questions (including multiple correct answers), provides explanations for incorrect answers, and references the source material for further study.

---

## Features

- Upload study materials in **PDF** or **Markdown (.md)** format.
- Automatically ingest content into a **vector store** for semantic retrieval.
- Generate quizzes using a **RAG (Retrieval-Augmented Generation) approach** powered by **Amazon Bedrock LLM (Nova Micro)**.
- Interactive quiz interface using **Streamlit**, with:
  - No default selections on answers.
  - Persistent session for user answers.
  - Explanations and source references for incorrect answers.
- Supports multiple correct answers (e.g., "A,D") and dynamically adjusts options.
- Clear all data button to reset session.

---

## Tech Stack

| Component | Technology / Library | Purpose |
|-----------|--------------------|---------|
| Frontend / UI | Streamlit | Interactive quiz interface and file upload |
| Backend / Quiz Logic | Python | Handles ingestion, quiz generation, and evaluation |
| Document Ingestion | Custom parsers (`PDFParser`, `MDParser`) | Parse PDFs and Markdown files into text chunks |
| Vector Store | FAISS | Store embeddings for semantic search |
| LLM & Embeddings | Amazon Bedrock (Nova Micro & Titan Embeddings) | Generate quiz questions and embeddings for RAG |
| Cloud Storage | AWS S3 | Store uploaded study materials |

---

## Input & Output

### Input:

- Study material files (`.pdf`, `.md`) uploaded through the UI.
- Optional query/topic for focused quiz generation.

### Output:

- Quiz with numbered questions and multiple-choice options (A, B, C, D if applicable).
- Hidden correct answers during quiz taking.
- On submission:
  - Score is calculated.
  - Explanations provided for incorrect answers.
  - Source chunks and file references displayed for further study.

---

## Future Improvements

1. **Advanced RAG Evaluation**:  
   - Use recall and reranking for RAG evaluation.
   - Highlight which context chunk contributed most to the answer for better learning.
2. **Interactive Feedback**:  
   - Show correct/incorrect answers **immediately** after selection without waiting for full submission.
3. **Expanded Data Sources**:  
   - Support additional file formats (Word, CSV).
   - Automatically sync new study materials added to S3 into the vector store.
4. **Quiz Personalization**:  
   - Generate quizzes based on difficulty level or topic tags.

---

## How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```
2. Set Environment varaibles in .env file
```bash  
S3_BUCKET=<your-s3-bucket>
AWS_REGION=<your-aws-region>
EMBED_MODEL_ID=<your-embed-model-id>
LLM_MODEL_ID=<your-llm-model-id>
```
3. To run locally:
```bash   
streamlit run app.py
```
