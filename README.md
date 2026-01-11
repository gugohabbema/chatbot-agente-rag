# 🤖 Chatbot Agêntico com RAG

Um sistema de IA agêntica que combina LLM com RAG (Retrieval-Augmented Generation) para criar um chatbot inteligente que consulta conhecimento externo antes de responder.

## 📋 Estrutura do Projeto

```
chatbot-agente-rag/
├── app.py                  # Interface Streamlit
├── agents.py               # Lógica dos agentes
├── rag.py                  # Sistema RAG
├── data/
│   └── conhecimento.txt    # Base de conhecimento
├── .env                    # Credenciais (criar manualmente)
└── requirements.txt        # Dependências
```

## 🚀 Instalação

1. **Criar ambiente virtual:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

2. **Instalar dependências:**
```bash
pip install -r requirements.txt
```

3. **Configurar variáveis de ambiente:**
   - Crie um arquivo `.env` na raiz do projeto
   - Adicione sua chave da OpenAI:
```
OPENAI_API_KEY=sk-seu-token-aqui
```
   ⚠️ **Importante**: O arquivo `.env` não é versionado por segurança. Crie-o localmente após clonar o repositório.

## ▶️ Execução

```bash
streamlit run app.py
```

O aplicativo será aberto no navegador (geralmente em `http://localhost:8501`).

## 🏗️ Arquitetura

O sistema é composto por três componentes principais:

1. **RAG (`rag.py`)**: Sistema de recuperação vetorial usando FAISS para buscar documentos relevantes
2. **Agente Orquestrador (`agents.py`)**: Decide quando consultar a base de conhecimento
3. **Interface (`app.py`)**: Interface conversacional com Streamlit que mantém memória da conversa

## 🧠 Como Funciona

1. O usuário faz uma pergunta
2. O agente orquestrador decide se precisa consultar a base de conhecimento
3. Se necessário, o RAG busca documentos relevantes usando busca vetorial
4. O LLM recebe a pergunta + contexto e gera uma resposta contextualizada
5. A resposta é exibida junto com o contexto usado (auditável)

## 📝 Base de Conhecimento

A base de conhecimento está em `data/conhecimento.txt`. Você pode modificar esse arquivo para adicionar mais informações relevantes ao seu domínio.

## 🔧 Personalização

- **Adicionar mais palavras-chave**: Edite a lista `keywords` em `agents.py`
- **Ajustar número de documentos recuperados**: Modifique o parâmetro `k` em `rag.search()`
- **Alterar modelo LLM**: Modifique o modelo em `app.py` (atualmente `gpt-4o-mini`)

## 📚 Próximos Passos

- Adicionar suporte a PDFs
- Implementar agentes de validação
- Adicionar memória por usuário
- Integrar múltiplas bases de conhecimento

