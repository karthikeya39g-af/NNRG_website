import urllib.parse
import urllib.request
import json
import re
from .base import BaseTool

class WebSearchTool(BaseTool):
    name = "web_search"
    description = "Searches the web for live, up-to-date information when data is missing from the local knowledge base."

    def execute(self, query: str = "", **kwargs) -> str:
        if not query:
            return "Error: No query provided."
            
        try:
            # Use DuckDuckGo Instant Answer API for fast, free live web search
            encoded_query = urllib.parse.quote(query)
            url = f"https://api.duckduckgo.com/?q={encoded_query}&format=json&no_html=1&skip_disambig=1"
            
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            
            with urllib.request.urlopen(req, timeout=3) as response:
                data = json.loads(response.read().decode())
                
            abstract = data.get("AbstractText", "")
            if abstract:
                return f"Search result for '{query}': {abstract}"
                
            related = data.get("RelatedTopics", [])
            snippets = []
            for item in related[:3]:
                text = item.get("Text")
                if text:
                    snippets.append(text)
                    
            if snippets:
                return f"Search results for '{query}': " + " ".join(snippets)
                
            return f"No live search results found for '{query}'."
            
        except Exception as e:
            return f"Web search attempted for '{query}', but encountered: {str(e)}"

    @classmethod
    def schema(cls) -> dict:
        return {
            "name": cls.name,
            "description": cls.description,
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to look up on the web."
                    }
                },
                "required": ["query"]
            }
        }
