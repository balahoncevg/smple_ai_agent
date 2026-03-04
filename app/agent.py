"""Main module of the AI agent."""
from langchain_community.llms import ollama
from langchain.agents import AgentType, initialize_agent
from langchain.tools import Tool
from langchain.memory import ConversationBufferMemory

from constants import LLM_TEMPERATURE, MODEL_URL, SYSTEM_PROMPT, YOUR_MODEL
from rag_tools import search_project
from tools import read_file, list_files


llm = ollama.Ollama(
    model=YOUR_MODEL,
    base_url=MODEL_URL,
    temperature=LLM_TEMPERATURE
)


tools = [
    Tool(
        name="SearchProject",
        func=search_project,
        description="Searches relevant parts of the code"
    ),
    Tool(
        name="ReadFile",
        func=read_file,
        description="Reads the file. Input: path, exmpl 'app/main.py'"
    ),
    Tool(
        name="ListFiles",
        func=list_files,
        description="Shows files in the directory. Input: path or '.'"
    )
]


memory = ConversationBufferMemory(memory_key="chat_history")


agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    memory=memory,
    verbose=True,
    agent_kwargs={"system_message": SYSTEM_PROMPT},
)


if __name__ == "__main__":
    print(
        "AI agent for analizing some code and logs. exit - To exit\n"
    )

    while True:
        query = input("YOU: ")
        if query.lower() in ("exit", "quit"):
            break

        result = agent.run(query)
        print(f"\nAI: {result}\n")
