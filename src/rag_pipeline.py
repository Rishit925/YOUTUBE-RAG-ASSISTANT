from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def create_retriever(youtube_url):

    # Get video ID
    video_id = youtube_url.split("v=")[1].split("&")[0]

    # Get transcript
    api = YouTubeTranscriptApi()

    transcript_list = api.fetch(
        video_id,
        languages=["en", "hi"]
    )

    transcript = " ".join(
        snippet.text for snippet in transcript_list
    )

    # Split transcript
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )

    chunks = splitter.create_documents([transcript])

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create FAISS vector store
    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    # Create retriever
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    return retriever