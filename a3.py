import requests
from bs4 import BeautifulSoup

def get_text(url: str = "http://toscrape.com", timeout: int = 10) -> str:
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    # Loại bỏ thẻ script, style không cần thiết
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    # Lấy văn bản, gộp dòng trống thừa và giữ sạch khoảng trắng
    lines = [line.strip() for line in soup.get_text(separator="\n").splitlines()]
    return "\n".join(line for line in lines if line)


if __name__ == "__main__":
    text = get_text()
    print(text)