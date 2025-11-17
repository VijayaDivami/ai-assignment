from pydantic_ai import RunContext
import httpx
import os
from datetime import datetime
import json
import re
from ddgs import DDGS


async def web_search(ctx: RunContext[str], query: str) -> str:
    """
    Search the web for information using multiple sources.
    
    Args:
        ctx: The run context
        query: The search query to look up
    
    Returns:
        Formatted search results with relevant information
    """
    try:
        async with httpx.AsyncClient(follow_redirects=True) as client:
            results = []
            
            # Method 1: Try Wikipedia OpenSearch API
            try:
                wiki_response = await client.get(
                    "https://en.wikipedia.org/w/api.php",
                    params={
                        "action": "opensearch",
                        "search": query,
                        "limit": 3,
                        "namespace": 0,
                        "format": "json"
                    },
                    timeout=10.0
                )
                
                if wiki_response.status_code == 200:
                    wiki_data = wiki_response.json()
                    if len(wiki_data) >= 4 and wiki_data[1]:
                        titles = wiki_data[1]
                        descriptions = wiki_data[2]
                        urls = wiki_data[3]
                        
                        results.append(f"**Wikipedia Results:**\n")
                        for i in range(min(len(titles), 3)):
                            if titles[i]:
                                results.append(f"{i+1}. **{titles[i]}**")
                                if i < len(descriptions) and descriptions[i]:
                                    results.append(f"   {descriptions[i]}")
                                if i < len(urls) and urls[i]:
                                    results.append(f"   🔗 {urls[i]}\n")
            except Exception as e:
                pass  # Try next method          
    except Exception as e:
        return f"Search error: {str(e)[:150]}"

async def duck_search(ctx: RunContext[str], query: str) -> str:
    """
    Perform a DuckDuckGo search and return formatted results.
    
    Args:
        ctx: The run context
        query: The search query to look up
    Returns:
        Formatted DuckDuckGo search results
    """ 
    with DDGS() as ddgs:
        results = []
        try:
            for r in ddgs.text(query, max_results=3):
                title = r.get('title', 'No Title')
                snippet = r.get('body', 'No Snippet')
                url = r.get('url', 'No URL')
                
                results.append(f"**{title}**\n{snippet}\n🔗 {url}\n")
        except Exception as e:
            return f"DuckDuckGo search error: {str(e)[:150]}"
        
        if results:
            return "**DuckDuckGo Results:**\n\n" + "\n".join(results)
        else:
            return "No results found on DuckDuckGo."

async def get_date_time(ctx: RunContext[str]) -> str:
    """
    Get the current date and time.
    
    Args:
        ctx: The run context
    
    Returns:
        Current date and time formatted as a string
    """
    now = datetime.now()
    return f"📅 Current date and time: {now.strftime('%A, %B %d, %Y at %I:%M:%S %p')}"
