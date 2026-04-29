from langchain_community.vectorstores import Milvus
from langchain.embeddings import OpenAIEmbeddings
from config import *

def get_vs():
    emb = OpenAIEmbeddings(model=EMBED_MODEL)
    return Milvus(
        embedding_function=emb,
        connection_args={"host": MILVUS_HOST, "port": MILVUS_PORT},
        collection_name="rag_pro"
    )
