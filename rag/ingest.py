from vectorstore.milvus_client import get_vs
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

def ingest(path):
    loader = TextLoader(path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    vs = get_vs()
    vs.add_documents(chunks)

    print(f"ingested {len(chunks)} docs")
