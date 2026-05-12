from duckduckgo_search import DDGS

def web_search(query: str):

    results = DDGS().text(query, max_results=3)

    formatted = []

    for result in results:
        formatted.append(
            f"Title: {result['title']}\n"
            f"Snippet: {result['body']}\n"
        )

    return "\n".join(formatted)