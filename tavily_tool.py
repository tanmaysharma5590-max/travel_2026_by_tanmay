from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

# https://www.tavily.com/ -> Signup -> Dashboard -> API Keys
# Key ko .env (local) ya Streamlit Secrets (deploy) me TAVILY_API_KEY naam se rakho.

_client = None


def _get_client():
    """Client lazily banta hai, taaki key missing hone par poora app import time pe crash na ho."""
    global _client
    if _client is None:
        _client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    return _client


def tavily_search(query):
    response = _get_client().search(query=query, max_results=5)

    results = []

    for i, r in enumerate(response["results"], 1):
        title = r.get("title", "Unknown")
        url = r.get("url", "")
        snippet = r.get("content", "").strip()
        # Keep only the first 300 characters to avoid wall-of-text
        if len(snippet) > 300:
            snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

        results.append(f"{i}. **{title}**\n   {url}\n   {snippet}")

    return "\n\n".join(results)
