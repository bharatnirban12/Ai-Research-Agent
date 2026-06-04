import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


class SearchService:
    def __init__(self):
        self.client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

    def search(self, query: str, max_results: int = 2) -> str:
        """
        Perform web search and return summarized content.
        """
        try:
            response = self.client.search(
                query=query,
                search_depth="advanced",
                max_results=max_results,
            )

            results = response.get("results", [])

            combined_text = ""

            for r in results:
                combined_text += f"\nTitle: {r.get('title')}\n"
                combined_text += f"Content: {r.get('content')}\n"
                combined_text += "-" * 50

            return combined_text.strip()

        except Exception as e:
            print(f"[SEARCH ERROR]: {e}")
            return "No search data available."