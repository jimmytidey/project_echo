# quick_search.py
# deps: pip install azure-search-documents python-dotenv  (dotenv is optional)

import os, sys
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
import dotenv

dotenv.load_dotenv()

endpoint = os.environ["AZURE_SEARCH_ENDPOINT"].rstrip("/")
key = os.environ["AZURE_SEARCH_KEY"]
index = os.environ.get("AZURE_SEARCH_INDEX", "kb-markdown")

query = "Flood management in Smallfield"
category = os.getenv("CATEGORY")  # optional: export CATEGORY='homes' to filter

client = SearchClient(endpoint, index, AzureKeyCredential(key))

kwargs = {
    "search_text": query,
    "top": int(os.getenv("TOP", "5")),
    "select": ["id", "title", "path", "category", "content"],
}

if category:
    cat = category.replace("'", "''")  # OData escaping
    kwargs["filter"] = f"category eq '{cat}'"

print(f"\nSearching '{index}' for: {query!r}  (category={category!r})\n")
for i, doc in enumerate(client.search(**kwargs), 1):
    title = doc.get("title") or doc.get("path") or doc.get("id")
    path = doc.get("path")
    cat = doc.get("category")
    score = getattr(doc, "score", None)
    snippet = (doc.get("content") or "").strip().replace("\r", " ")
    if len(snippet) > 180:
        snippet = snippet[:180] + "…"
    print(f"{i}. {title}")
    print(f"   path={path}  category={cat}  score={score}")
    print(f"   {snippet}\n")
