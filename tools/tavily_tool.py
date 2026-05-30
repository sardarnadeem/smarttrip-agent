import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def tavily_search(query: str, max_results: int = 5) -> str:
    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return "Tavily API key is missing. Add TAVILY_API_KEY to your .env file."

    try:
        client = TavilyClient(api_key=api_key)

        response = client.search(
            query=query,
            max_results=max_results,
            search_depth="basic"
        )

        results = response.get("results", [])

        if not results:
            return "No useful Tavily search results found."

        output = []

        for item in results:
            title = item.get("title", "No title")
            url = item.get("url", "")
            content = item.get("content", "No summary available")

            output.append(f"Title: {title}\nURL: {url}\nSummary: {content}")

        return "\n\n".join(output)

    except Exception as e:
        return f"Tavily search failed: {e}"