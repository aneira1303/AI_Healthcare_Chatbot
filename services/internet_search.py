print("Loading internet_search.py...")

try:
    from langchain_community.tools import DuckDuckGoSearchResults
    print("DuckDuckGoSearchResults imported successfully.")
except Exception as e:
    print("IMPORT ERROR:", e)
    raise

search = DuckDuckGoSearchResults()

def search_web(query):
    return search.run(query)