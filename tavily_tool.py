import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def tavily_search(query: str, max_results: int = 5) -> str:
    """Tavily se web search karke results text mein return karta hai."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        try:
            import streamlit as st
            api_key = st.secrets.get("TAVILY_API_KEY")
        except Exception:
            api_key = None

    if not api_key:
        return "Error: TAVILY_API_KEY set nahi hai."

    try:
        client = TavilyClient(api_key=api_key)
        response = client.search(query=query, max_results=max_results)
    except Exception as e:
        return f"Search failed: {e}"

    results = response.get("results", [])
    if not results:
        return "Koi result nahi mila."

    lines = []
    for r in results:
        title = r.get("title", "")
        url = r.get("url", "")
        content = r.get("content", "")
        lines.append(f"{title}\n{content}\nSource: {url}")
    return "\n\n".join(lines)
