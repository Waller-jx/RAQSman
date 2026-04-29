from vectorstore.milvus_client import get_vs

def retriever():
    return get_vs().as_retriever(search_kwargs={"k": 3})
