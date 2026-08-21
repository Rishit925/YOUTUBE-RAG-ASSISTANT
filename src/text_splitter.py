from langchain_text_splitters import RecursiveCharacterTextSplitter
from transcript import get_transcript

video_id = "Gfr50f6ZBvo"

transcript = get_transcript(video_id)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=200
)

chunks = splitter.create_documents([transcript])

print("Number of chunks:", len(chunks))
print(chunks[0].page_content)