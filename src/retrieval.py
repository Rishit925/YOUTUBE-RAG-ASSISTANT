from vectorstore import vectorstore

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)

question = "What is nuclear fusion?"

docs = retriever.invoke(question)

for doc in docs:
    print(doc.page_content)
    print("--------------------")