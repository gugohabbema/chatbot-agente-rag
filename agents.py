class OrchestratorAgent:
    """Agente orquestrador que decide quando usar RAG"""
    
    def __init__(self, rag):
        self.rag = rag
    
    def decide(self, question):
        """
        Decide se a pergunta precisa consultar a base de conhecimento.
        Lógica simples baseada em palavras-chave.
        """
        keywords = [
            "final", "copa", "quem", "quando", 
            "onde", "venceu", "ganhou", "Brasil",
            "1970", "México"
        ]
        needs_rag = any(k in question.lower() for k in keywords)
        return needs_rag
    
    def retrieve_context(self, question):
        """Recupera contexto relevante da base"""
        return self.rag.search(question, k=3)

