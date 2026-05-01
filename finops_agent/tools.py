from duckduckgo_search import DDGS

def google_search(query: str, num_results: int = 5) -> str:
    """
    Searches the web for the given query and returns a summary of the results.
    
    Args:
        query: The search term to look for.
        num_results: The number of results to return.
        
    Returns:
        A string containing the search results (URLs and titles).
    """
    results = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=num_results):
                results.append(f"{r['title']}: {r['href']}")
        
        if not results:
            return "No results found for your query."
        
        return "Search results:\n" + "\n".join(results)
    except Exception as e:
        return f"Error performing search: {str(e)}"

# Example of another tool if needed
def get_current_date() -> str:
    """Returns the current date."""
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d")
