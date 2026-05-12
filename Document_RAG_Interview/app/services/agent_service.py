from app.tools.web_search import web_search
from app.tools.calculator import calculator

def use_tools(query: str):

    query_lower = query.lower()

    if any(word in query_lower for word in ["calculate", "+", "-", "*", "/"]):

        expression = (
            query_lower
            .replace("calculate", "")
            .strip()
        )

        return calculator(expression)

    if any(word in query_lower for word in ["latest", "news", "current", "today"]):

        return web_search(query)

    return None