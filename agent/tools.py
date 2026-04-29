from langchain.tools import Tool
from rag.retriever import retriever

ret = retriever()

def kb(q: str):
    docs = ret.get_relevant_documents(q)
    return "\n".join([d.page_content for d in docs])

def logs(_):
    return "RabbitMQ connection limit reached at 3000"

def metrics(_):
    return "CPU 70%, MEM 65%"

TOOLS = [
    Tool(name="KB", func=kb, description="知识库查询"),
    Tool(name="LOG", func=logs, description="日志分析"),
    Tool(name="METRIC", func=metrics, description="系统状态")
]
