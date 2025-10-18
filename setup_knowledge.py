from agno.knowledge.markdown import MarkdownKnowledgeBase
from agno.vectordb.pgvector import PgVector
from agno.embedder.mistral import MistralEmbedder
from dotenv import load_dotenv
import os
from pathlib import Path

# ================================================================
# 🧱 SETUP KNOWLEDGE BASE for Market Modeling
# ================================================================

load_dotenv()

# Path to the markdown knowledge file
knowledge_path = Path(__file__).parent / "knowledge" / "Market_Modeling_Knowledge.md"

# Database URL for PgVector
DB_URL = os.getenv("MARKET_DB_URL") or "postgresql+psycopg://ai:ai@localhost:5532/ai"

# ================================================================
# 🧩 Knowledge Base Initialization
# ================================================================
try:
    knowledge_base = MarkdownKnowledgeBase(
        path=str(knowledge_path),
        vector_db=PgVector(
            table_name="market_modeling_knowledge",
            db_url=DB_URL,
            embedder=MistralEmbedder(api_key=os.getenv("MISTRAL_API_KEY")),
        ),
    )

    print("📚 Loading Market_Modeling_Knowledge.md into PgVector...")
    knowledge_base.load(recreate=True)
    print("✅ Market Modeling Knowledge Base successfully initialized!")

except Exception as e:
    print(f"⚠️ Error initializing knowledge base: {e}")
    print("Continuing without vectorized knowledge...")

# ================================================================
# ✅ Export for use in other modules
# ================================================================
__all__ = ["knowledge_base"]
