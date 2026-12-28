from crewai.tools import tool
from ddgs import DDGS


@tool("Web Search")
def web_search(query: str) -> str:
    """Search the web using DuckDuckGo and return titles, URLs, and snippets."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
        if not results:
            return "No search results found."

        formatted = []
        for idx, item in enumerate(results, start=1):
            title = item.get("title", "No title")
            href = item.get("href", "")
            body = item.get("body", "")
            formatted.append(f"{idx}. {title}\n   URL: {href}\n   Summary: {body}")
        return "\n\n".join(formatted)
    except Exception as exc:
        return f"Web search failed: {exc}"
