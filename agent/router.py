# 简单Router（可扩展为LLM Router）

def route(q: str):
    if "日志" in q:
        return "LOG"
    if "CPU" in q or "内存" in q:
        return "METRIC"
    return "KB"
