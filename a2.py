import requests
from bs4 import BeautifulSoup


def get_link(url: str = "http://toscrape.com", timeout: int = 10) -> dict:
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")
    title = soup.title.text.strip() if soup.title and soup.title.text else ""
    links = list(dict.fromkeys(a["href"] for a in soup.find_all("a", href=True)))

    return {"title": title, "links": links}