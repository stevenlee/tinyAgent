from langchain_core.tools import tool
from duckduckgo_search import DDGS

@tool
def search_web(query: str) -> str:
    """Use this tool to search the web for current events, facts, or any information you don't know."""
    try:
        results = []
        with DDGS() as ddgs:
            # 抓取前 3 筆結果
            for r in ddgs.text(query, max_results=3):
                results.append(f"Title: {r['title']}\nSnippet: {r['body']}\nURL: {r['href']}")
        
        if not results:
            return "No results found."
        
        return "\n\n".join(results)
    except Exception as e:
        return f"Error occurred during search: {str(e)}"
