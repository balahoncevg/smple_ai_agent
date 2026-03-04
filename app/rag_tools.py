"""RAG tools for the agent."""
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

from constants import EMBEDDINGS_MODEL, MODEL_URL, PAGE_SIZE, PERSIST_DIR


embeddings = OllamaEmbeddings(
    model=EMBEDDINGS_MODEL,
    base_url=MODEL_URL
)

vector_db = Chroma(
    persist_directory=PERSIST_DIR,
    embedding_function=embeddings
)

retriever = vector_db.as_retriever(search_kwargs={"k": 4})


def search_project(query: str):
    """
    Semantic search trhough your project.
    """
    docs = retriever.get_relevant_documents(query)

    result = ""
    for doc in docs:
        result += f"\n---\nFile: {doc.metadata.get('source')}\n"
        result += doc.page_content[:PAGE_SIZE]

    return result
