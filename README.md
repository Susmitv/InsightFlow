InsightFlow

This project is a multimodal AI assistant made using FastAPI.
The application accepts Images, PDFs, Audio files and text prompts, then tries to understand what the user wants to do and performs the required task automatically.

Supported File Types
- Text
- Image (JPG / PNG)
- PDF
- Audio (MP3 / WAV / M4A)
Main Features
- OCR Text Extraction
  The application uses Tesseract OCR to read text from uploaded images.
It also returns:

- cleaned text
- OCR confidence score
- PDF Processing
  PDF files are processed using pdfplumber.
The app extracts text directly from PDFs and also checks if OCR fallback might be needed for scanned files.

 - Audio Transcription
Audio files are converted into text using faster-whisper.
The extracted transcript can later be:
summarized
analyzed
used for question answering
Intent Detection
 - youtube transciption
Youtube links are used to get the transcription of videos and then used to Give short explanation about that video

The app tries to understand what the user wants to do from the prompt.
Some supported workflows are:

- Summary generation
- Sentiment analysis
- Question answering
- Code explanation
- Follow-up Question Handling
If the user prompt is not clear enough, the system asks a follow-up question before continuing.

Example prompts:

Analyze this
Explain this

Instead of guessing, the application asks for clarification.

    RAG Pipeline

    A simple RAG (Retrieval-Augmented Generation) pipeline is used for question answering from uploaded documents.

Flow:

- Extract text
- Split into chunks
- Generate embeddings
- Retrieve relevant chunks
- Send context to local LLM
- FAISS is used for vector similarity search.

Execution Logs

The application stores small execution logs so the workflow can be tracked easily.

Example:

Detected pdf file
PDF text extraction completed
Summary generated

These logs help make the workflow more explainable.

    Tech Stack
 Backend
- FastAPI
- Python
 AI / NLP Tools
- Tesseract OCR
- pdfplumber
- faster-whisper
- sentence-transformers
- FAISS
- Ollama
- Phi local model
 Frontend
- HTML
- CSS
- JavaScript
 Project Structure
app/
-Agent/
   - Plan.py
   - followup.py
-Rag/
   - rag.py

-Routes/
   ─ routes.py

-Services/
   - llm.py

─ Tools/
   ─ detector.py
   ─ ocr.py
   ─ pdf.py
   ─ audio.py
   - yt.py

─ utils/
   ─ logs.py

- frontend/
   ─ index.html
   ─ style.css
- main.py

Setup Instructions
1. Clone Repository
git clone <your-github-link>
cd project-folder

2. Create Virtual Environment
python -m venv venv
Activate virtual environment:
Windows
venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

4. Install Ollama
Download Ollama from:
Ollama Official Website
Run local model:
ollama run phi

5. Run Backend
uvicorn app.main:app --reload
Backend runs on:
http://127.0.0.1:8000

6. Run Frontend
Inside frontend folder:
python -m http.server 5500
Open:
http://127.0.0.1:5500

Sample Prompts
- PDF Summary
- Give summary
- Sentiment Analysis
- Analyze sentiment
- Code Explanation
- Explain this code
- Audio Summary
- Summarize this audio
- Question Answering
- Answer question from this document

Architecture Flow
- Frontend
- FastAPI Backend
- Intent Planner
- Tool Routing
- OCR / PDF / Audio Extraction
- RAG Retrieval
- Local LLM (Ollama + Phi)
- Final Response

Built as part of the DataSmith AI Gen AI Assignment.