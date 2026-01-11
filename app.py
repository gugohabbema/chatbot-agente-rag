import streamlit as st
from openai import OpenAI
from rag import RAG
from agents import OrchestratorAgent
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Configuração da página
st.set_page_config(
    page_title="Chat IA Agêntica", 
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Chat com IA Agêntica + RAG")
st.caption("Um assistente que consulta conhecimento antes de responder")

# Inicializar memória da conversa
if "messages" not in st.session_state:
    st.session_state.messages = []

# Carregar base de conhecimento
@st.cache_resource
def load_rag():
    with open("data/conhecimento.txt") as f:
        docs = [line.strip() for line in f if line.strip()]
    return RAG(docs)

rag = load_rag()
agent = OrchestratorAgent(rag)

# Exibir histórico de conversa
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "context" in msg:
            with st.expander("📚 Contexto usado"):
                st.info("\n\n".join(msg["context"]))

# Input do usuário
question = st.chat_input("Digite sua pergunta...")

if question:
    # Adicionar pergunta ao histórico
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    
    with st.chat_message("user"):
        st.markdown(question)
    
    # Decisão do agente
    context = []
    if agent.decide(question):
        with st.spinner("🔍 Consultando base de conhecimento..."):
            retrieved = agent.retrieve_context(question)
            context = retrieved
    
    # Construir prompt para o LLM
    if context:
        prompt = f"""Você é um assistente preciso que responde com base em fatos.
Contexto da base de conhecimento (priorize usar essas informações):
{chr(10).join(context)}

Pergunta do usuário: {question}

Instruções:
- Se a resposta estiver no contexto acima, use APENAS essas informações.
- Se o contexto não contiver informações suficientes, você pode usar seu conhecimento geral para complementar a resposta.
- Sempre seja claro e direto."""
    else:
        prompt = question
    
    # Gerar resposta
    with st.spinner("💭 Processando resposta..."):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
    
    answer = response.choices[0].message.content
    
    # Adicionar resposta ao histórico
    message_data = {"role": "assistant", "content": answer}
    if context:
        message_data["context"] = context
    
    st.session_state.messages.append(message_data)
    
    # Exibir resposta
    with st.chat_message("assistant"):
        st.markdown(answer)
        if context:
            with st.expander("📚 Contexto usado"):
                st.info("\n\n".join(context))

