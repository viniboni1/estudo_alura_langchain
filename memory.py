from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

memory = {}
session_id = "alura_langchain"

def get_session_history(session_id:str):
    if session_id not in memory:
        memory[session_id] = InMemoryChatMessageHistory()
    return memory[session_id]

#wrap_with_history = RunnableWithMessageHistory(
#
#
#)