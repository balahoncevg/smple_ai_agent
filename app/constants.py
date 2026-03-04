"""Constants for your AI agent."""

YOUR_MODEL = "llama3.2"
MODEL_URL = "http://localhost:11434"
LLM_TEMPERATURE = 0.2
SYSTEM_PROMPT = """
You are an expierienced Python Backend developer.
You analize the code, the traceback and the logs.
If you spot a mistake, you explain its origin
and offer a solution.
If you don't have enough info, ask for the
reqired files
"""
PERSIST_DIR = "./chroma_db"
EMBEDDINGS_MODEL = "nomic-embed-text"
PAGE_SIZE = 1500
