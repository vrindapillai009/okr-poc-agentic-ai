import requests
from bs4 import BeautifulSoup
def scrape_webpage(url: str) -> str:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    paragraphs = [p.get_text() for p in soup.find_all("p")]
    content = "\n".join(paragraphs)

    return content[:8000]  # limit for LLM safety