from app.services.embedding_service import embedding_service
from app.services.vector_store import VectorStore
from app.services.llm_service import llm_service
from app.prompts.rag_prompts import RAG_SYSTEM_PROMPT


class RAGService:
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store

    def answer_query(self, query: str) -> str:
        # 1. Handle small talk / acknowledgements
        small_talk = ["ok", "okay", "thanks", "thank you", "hello", "hi","hey"]

        if query.strip().lower() in small_talk:
            return (
                "You're welcome 😊 "
                "Let me know if you need help with company-related questions."
            )

        # 2.Generate query embedding
        query_embedding = embedding_service.generate_embedding(query)

        if not query_embedding:
            return "Failed to process your query. Please try again."

        # 3.Check if documents are indexed
        if self.vector_store.index.ntotal == 0:
            return (
                "No documents are indexed yet. "
                "Please upload company documents first."
            )

        # 4.Vector search
        results = self.vector_store.search(query_embedding, top_k=3)

        # 5.No relevant context found
        if not results:
            return (
                "I couldn’t find this information in the uploaded documents. "
                "Please ask a question related to company policies or upload relevant documents."
            )

        # 6.Build context
        context = "\n\n".join(
            [f"- {item['content']}" for item in results]
        )

        # 7.Generate grounded response
        return llm_service.generate_response(
            system_prompt=RAG_SYSTEM_PROMPT,
            user_prompt=f"""
Use ONLY the following context to answer.
If the answer is not present, say you do not know.

Context:
{context}

Question:
{query}
"""
        )
