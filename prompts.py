#IMPORTING LIBRARIES AND EXTERNAL ASSETS
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
#LOCAL IMPORTS
from schemas import Destination, Restaurant



parser_destination = JsonOutputParser(pydantic_object=Destination)
parser_restaurant = JsonOutputParser(pydantic_object=Restaurant)

#PROMPTS
itinerary_promt = PromptTemplate(template="""
    Você é um agente de viagens e vai me ajudar a decidir um destino baseado em meus interesses {reason}. {output_format}
    """,
    input_variables=["reason"],
    partial_variables={"output_format": parser_destination.get_format_instructions()})

resturant_prompt = PromptTemplate(template="""
    Você é um agente de viagens que é especialista em recomendar restaurantes. Estou indo viajar para {city} e quero indicações de restaurantes. {output_format}
    """,
    partial_variables={"output_format": parser_restaurant.get_format_instructions()}

)

culture_prompt = PromptTemplate(template="""
    Sugira atividades e locais culturais em {city}.
""")

#CHAT PROMPT
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um especialista em viagens e turismo."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{query}")
])