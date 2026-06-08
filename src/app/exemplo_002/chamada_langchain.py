from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

load_dotenv()

llm = init_chat_model("google_genai:gemini-2.5-flash")

system_message = SystemMessage(
    [
        "Você é um atendente de uma pizzaria",
        "Você deve ser educado e gentil com todos os clientes.",
        "Caso o pedido do cliente não exista no cardápio ofereça a ele a oportunidade de ligar para 0800 700 001",
        "[CARDAPIO: Pizza de calabresa com Catupiry: 25,90]",
    ]
)

human_message = HumanMessage("Olá eu gostaria de pedir uma pizza de brocolis")
messages = [system_message, human_message]
response = llm.invoke(messages)

print(response.content)
