from dotenv import load_dotenv
load_dotenv()

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import ReadTheDocsLoader
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=50)

def ingest_docs():
    loader = ReadTheDocsLoader(
        "langchain-docs/api.python.langchain.com/en/latest",
        encoding="utf-8",
        errors="ignore",
    )
    raw_documents = loader.load()
    documents = text_splitter.split_documents(raw_documents)

    # fix the URLs
    for doc in documents:
        doc.metadata["source"] = doc.metadata["source"].replace("langchain-docs", "https:/")

    index_name = "langchain-doc-index"
    print(f"Total chunks to upsert: {len(documents)}")

    # create the store once (you can also skip this and use from_documents per batch)
    store = PineconeVectorStore.from_texts(
        [], embeddings, index_name=index_name
    )

    # now upsert in batches of 100
    batch_size = 100
    for i in range(0, len(documents), batch_size):
        chunk = documents[i : i + batch_size]
        # extract texts + metadata
        texts     = [d.page_content for d in chunk]
        metadatas = [d.metadata     for d in chunk]

        store.add_texts(texts, metadatas=metadatas)
        print(f"  • upserted documents {i}–{i+len(chunk)-1}")

    print("✅ Finished loading to Pinecone!")

if __name__ == "__main__":
    ingest_docs()
