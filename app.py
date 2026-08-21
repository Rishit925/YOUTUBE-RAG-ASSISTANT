import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from src.rag_pipeline import create_retriever


load_dotenv()

st.title("YouTube RAG Assistant")
st.write("Ask questions about any YouTube video.")


if "retriever" not in st.session_state:
    st.session_state.retriever = None


# YouTube URL
youtube_url = st.text_input("Enter YouTube URL:")


# Process video
if st.button("Process Video"):

    if youtube_url:

        try:

            with st.spinner("Processing video..."):

                retriever = create_retriever(youtube_url)

                st.session_state.retriever = retriever

            st.success("Video processed successfully!")

        except Exception:

            st.error(
                "Could not process this video. "
                "Please check the URL and make sure "
                "the video has captions."
            )

    else:

        st.warning("Please enter a YouTube URL.")


# Question section
if st.session_state.retriever:

    st.divider()

    question = st.text_input(
        "Ask a question about the video:"
    )

    if st.button("Ask"):

        if question:

            with st.spinner("Generating answer..."):

                # Retrieve relevant chunks
                docs = st.session_state.retriever.invoke(
                    question
                )

                # Create context
                context = "\n\n".join(
                    doc.page_content for doc in docs
                )

                # Gemini
                llm = ChatGoogleGenerativeAI(
                    model="gemini-3.6-flash"
                )

                # Prompt
                prompt = f"""
Answer the question using only the context below.

If the answer is not present in the context,
say that the information is not available
in the video.

Context:
{context}

Question:
{question}

Answer:
"""

                answer = llm.invoke(prompt)

            st.subheader("Answer")

            if isinstance(answer.content, list):

                st.write(
                    answer.content[0]["text"]
                )

            else:

                st.write(answer.content)

        else:

            st.warning("Please enter a question.")