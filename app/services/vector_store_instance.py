from app.services.vector_store import VectorStore

# OpenAI embedding dimension
VECTOR_DIMENSION = 1536

# Shared vector store instance
vector_store = VectorStore(dimension=VECTOR_DIMENSION)
