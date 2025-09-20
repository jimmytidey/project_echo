import os, json
from typing import List, Dict, Any, Optional

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from openai import AzureOpenAI

try:
    from crewai_tools import tool
except Exception:
    from crewai.tools import tool  # older CrewAI

# Chainlit logger is optional here (tool may run outside Chainlit)
try:
    import chainlit as cl
except Exception:
    cl = None

load_dotenv()

SEARCH_ENDPOINT = os.environ["AZURE_SEARCH_ENDPOINT"].rstrip("/")
SEARCH_KEY = os.environ["AZURE_SEARCH_KEY"]
SEARCH_INDEX = os.environ.get("AZURE_SEARCH_INDEX", "kb-markdown")

DEFAULT_CATEGORY = os.getenv("KB_DEFAULT_CATEGORY", "").strip() or None
MAX_SNIPPET_CHARS = int(os.getenv("KB_MAX_SNIPPET_CHARS", "480"))
TOP_K = int(os.getenv("KB_TOP_K", "5"))

EMBED_DEPLOYMENT = os.environ["AZURE_OPENAI_EMBED_DEPLOYMENT"]
_openai = AzureOpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    api_version=os.environ.get("AZURE_OPENAI_API_VERSION", "2024-06-01"),
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
)
_search = SearchClient(SEARCH_ENDPOINT, SEARCH_INDEX, AzureKeyCredential(SEARCH_KEY))

def _log(msg: str):
    if cl and hasattr(cl, "logger"):
        cl.logger.info("KB search " + msg)
    else:
        print(msg)

def _snippet(s: str, limit: int = MAX_SNIPPET_CHARS) -> str:
    s = (s or "").strip().replace("\r", " ")
    return (s[:limit] + "…") if len(s) > limit else s

def _make_filter(category: Optional[str]) -> Optional[str]:
    if not category:
        return None
    return "category eq '" + category.replace("'", "''") + "'"


def _embed(text: str) -> List[float]:
    return _openai.embeddings.create(model=EMBED_DEPLOYMENT, input=[text]).data[0].embedding

@tool("kb_search")
def kb_search(query: str, top_k: int = TOP_K, category: Optional[str] = DEFAULT_CATEGORY) -> str:
    """Search the knowledge base."""
    q = (query or "").strip()
    _log(f"[kb_search] START query={q!r} top_k={top_k} category={category!r}")

    try:
        emb = _embed(q) if q else None
        _log(f"[kb_search] embedding={'yes' if emb else 'no'}")
    except Exception as e:
        _log(f"[kb_search] embedding FAILED: {e} — falling back to keyword only")
        emb = None

    kwargs: Dict[str, Any] = {
        "search_text": q if q else "*",
        "top": int(top_k),
        "select": ["id", "title", "path", "category", "content"],
    }
    filt = _make_filter(category)
    if filt:
        kwargs["filter"] = filt
    if emb:
        kwargs["vector_queries"] = {"value": emb, "k": int(top_k), "fields": "contentVector"}

    items = []
    for doc in _search.search(**kwargs):
        items.append({
            "id": doc.get("id"),
            "title": doc.get("title"),
            "path": doc.get("path"),
            "category": doc.get("category"),
            "score": getattr(doc, "score", None),
            "snippet": _snippet(doc.get("content", "")),
        })

    _log(f"[kb_search] DONE results={len(items)}")
    return json.dumps({"query": q, "category": category, "count": len(items), "items": items}, ensure_ascii=False)