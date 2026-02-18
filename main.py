#IMPORTING LIBRARIES AND EXTERNAL ASSETS
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.globals import set_debug
#LOCAL IMPORTS
from factory import get_model
import prompts
import memory

#DEBUGGIN
#set_debug(True)

#chain_1 = prompts.itinerary_promt | model | prompts.parser_destination

#chain_2 = prompts.resturant_prompt | model | prompts.parser_restaurant

#chain_3 = prompts.culture_prompt | model | prompts.StrOutputParser()

question_list =[
    "Quero visitar um lugar no Brasil, famoso por praia.",
    "Qual seria a melhor época do ano para essa vigem?"
]

chain = prompts.chat_prompt | get_model() | prompts.StrOutputParser()

chain_memory = RunnableWithMessageHistory(
    runnable=chain,
    get_session_history=memory.get_session_history,
    input_messages_key=("query"),
    history_messages_key=("history")
)



for question in question_list:
    resposta = chain_memory.invoke(
        {"query": question},
        config={"configurable": {"session_id": memory.session_id}}
    )
    print ("O usuário: ", question, "\n")
    print ("A IA: ", resposta, "\n")



#response = chain.invoke({"reason": "tecnologia"})

#print (response)
