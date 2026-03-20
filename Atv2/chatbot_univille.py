import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Carrega variáveis do .env
load_dotenv()

# Configuração da API Key do Groq
os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')

# Inicialização do modelo
chat = ChatGroq(model='llama-3.3-70b-versatile')
igrate
@
def resposta_bot(mensagens):
    mensagens_modelo = [('system', 'Você é um treinador de futebol da Univille AI')]
    mensagens_modelo += mensagens
    template = ChatPromptTemplate.from_messages(mensagens_modelo)
    chain = template | chat
    return chain.invoke({}).content

print('Bem-vindo ao Univille AI! (Digite x se você desejar sair!)\n')

mensagens = []
while True:
    pergunta = input('Usuário: ')
    if pergunta.lower() == 'x':
        break
    mensagens.append(('user', pergunta))
    resposta = resposta_bot(mensagens)
    mensagens.append(('assistant', resposta))
    print(f'Bot: {resposta}\n')

print('\nMuito obrigado por utilizar o Univille AI!')
print(f'\nHistórico de mensagens: {mensagens}')
