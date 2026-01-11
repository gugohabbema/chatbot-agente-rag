# 🚀 Guia para Publicar no GitHub

## Passo a Passo

### 1. Inicializar o repositório Git

```bash
git init
```

### 2. Adicionar todos os arquivos

```bash
git add .
```

### 3. Verificar quais arquivos serão commitados (opcional)

```bash
git status
```

Você deve ver arquivos como:
- `app.py`
- `agents.py`
- `rag.py`
- `requirements.txt`
- `README.md`
- `data/conhecimento.txt`
- `.gitignore`

**IMPORTANTE**: O arquivo `.env` NÃO deve aparecer (está no .gitignore)

### 4. Fazer o commit inicial

```bash
git commit -m "Initial commit: Chatbot Agêntico com RAG"
```

### 5. Criar repositório no GitHub

1. Acesse [GitHub](https://github.com)
2. Clique em "New repository" (ou vá em https://github.com/new)
3. Escolha um nome para o repositório (ex: `chatbot-agente-rag`)
4. **NÃO** marque "Initialize with README" (já temos um)
5. Clique em "Create repository"

### 6. Conectar repositório local ao GitHub

Após criar o repositório, o GitHub mostrará comandos. Use estes (substitua `SEU_USUARIO` pelo seu username):

```bash
git remote add origin https://github.com/SEU_USUARIO/chatbot-agente-rag.git
git branch -M main
git push -u origin main
```

**Ou se preferir usar SSH:**

```bash
git remote add origin git@github.com:SEU_USUARIO/chatbot-agente-rag.git
git branch -M main
git push -u origin main
```

### 7. Verificar

Acesse seu repositório no GitHub e confira se todos os arquivos foram enviados corretamente.

## ⚠️ Lembrete Importante

O arquivo `.env` com sua chave da OpenAI **NÃO** será enviado ao GitHub (está protegido pelo `.gitignore`). Isso é uma boa prática de segurança!

Se outras pessoas clonarem seu repositório, elas precisarão criar seu próprio arquivo `.env` localmente.

## 📝 Comandos Úteis para o Futuro

**Verificar status:**
```bash
git status
```

**Adicionar mudanças:**
```bash
git add .
git commit -m "Descrição das mudanças"
git push
```

**Ver histórico:**
```bash
git log --oneline
```

