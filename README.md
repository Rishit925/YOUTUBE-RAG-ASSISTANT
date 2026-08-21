# YOUTUBE RAG ASSISTANT

A simple Generative AI application that lets users ask questions about YouTube videos. The application retrieves the video's transcript, splits it into smaller chunks, converts those chunks into embeddings, stores them in a FAISS vector database, retrieves the most relevant information for a question, and uses Gemini to generate an answer.

## 🚀 Live Demo

[**Try the YouTube RAG Assistant →**](https://youtube-rag-assistant-ajwkhnzthvs85z7q39sz9a.streamlit.app/)

## 📌 Features

- Enter a YouTube video URL
- Extract English or Hindi transcripts
- Split transcripts into smaller chunks
- Create embeddings using Hugging Face
- Store embeddings using FAISS
- Retrieve relevant parts of the transcript
- Ask multiple questions about the same video
- Generate answers using Google Gemini
- Simple Streamlit interface
- Deployed on Streamlit Community Cloud

## 🔄 How It Works

    YouTube URL
         ↓
    Transcript Extraction
         ↓
    Text Splitting
         ↓
    Hugging Face Embeddings
         ↓
    FAISS Vector Store
         ↓
    Relevant Chunk Retrieval
         ↓
    Google Gemini
         ↓
    Final Answer

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini
- Hugging Face Sentence Transformers
- FAISS
- YouTube Transcript API

## 📂 Project Structure

    YOUTUBE_PROJECT/
    │
    ├── app.py
    ├── requirements.txt
    ├── .gitignore
    │
    └── src/
        ├── rag_pipeline.py
        ├── transcript.py
        ├── text_splitter.py
        ├── vectorstore.py
        ├── retrieval.py
        ├── gemini.py
        └── rag.py

## ⚙️ How to Run Locally

### 1. Clone the Repository

    git clone https://github.com/Rishit925/YOUTUBE-RAG-ASSISTANT.git
    cd YOUTUBE-RAG-ASSISTANT

### 2. Create and Activate a Virtual Environment

    python -m venv venv

**Windows:**

    venv\Scripts\activate

### 3. Install Dependencies

    pip install -r requirements.txt

### 4. Add Your Gemini API Key

Create a `.env` file in the project root:

    GOOGLE_API_KEY=your_gemini_api_key

> **Important:** Never upload your `.env` file or API key to GitHub.

### 5. Run the Application

    streamlit run app.py

## 💡 Example Usage

1. Open the application.
2. Enter a YouTube video URL.
3. Click **Process Video**.
4. Wait for the video to be processed.
5. Ask a question about the video.
6. Click **Ask** to receive an answer.
7. Continue asking multiple questions about the same video.

The video only needs to be processed once before asking multiple questions.

## 🧠 What I Learned

This project helped me understand the basic workflow of a Retrieval-Augmented Generation (RAG) application:

- Working with YouTube transcripts
- Text chunking
- Embeddings
- Vector databases
- Similarity-based retrieval
- Prompting an LLM with retrieved context
- Building a GenAI application with Streamlit
- Using Gemini through LangChain
- Deploying a GenAI application

## 🚀 Future Improvements

- Support more transcript languages
- Improve YouTube URL validation
- Add chat history
- Add source and timestamp references
- Improve UI and user experience
- Add transcript download options

## 👨‍💻 Author

**Rishit Mahindru**

GitHub: [Rishit925](https://github.com/Rishit925)
