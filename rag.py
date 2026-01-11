from openai import OpenAI
import faiss
import numpy as np
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class RAG:
    """Sistema de Recuperação Aumentada por Geração"""
    
    def __init__(self, texts):
        self.texts = texts
        self.index = self._create_index(texts)
    
    def _embed(self, text):
        """Gera embedding para um texto"""
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return np.array(response.data[0].embedding)
    
    def _create_index(self, texts):
        """Cria índice vetorial FAISS"""
        print("🔄 Criando índice de embeddings...")
        embeddings = [self._embed(t) for t in texts]
        dimension = len(embeddings[0])
        index = faiss.IndexFlatL2(dimension)
        index.add(np.array(embeddings))
        print(f"✅ Índice criado com {len(texts)} documentos")
        return index
    
    def search(self, query, k=2):
        """Busca os k documentos mais similares"""
        query_embedding = self._embed(query)
        distances, indices = self.index.search(
            np.array([query_embedding]), k
        )
        results = [self.texts[i] for i in indices[0]]
        return results

