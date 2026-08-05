from langchain_community.tools import DuckDuckGoSearchResults

def search_web(query):
    try:
        search = DuckDuckGoSearchResults()
        return search.invoke(query)
    except Exception as e:
        return f"Internet search unavailable: {e}"