import requests
from bs4 import BeautifulSoup

# 1. Gửi yêu cầu tải nội dung trang web
url = "http://toscrape.com"
response = requests.get(url)

# 2. Dùng BeautifulSoup phân tích mã HTML
soup = BeautifulSoup(response.text, "lxml")

# 3. Lấy tiêu đề của trang web
print("Tiêu đề trang:", soup.title.text)
print("-" * 40)

links = dict.fromkeys(a["href"] for a in soup.find_all("a", href=True))
for link in links:
    print(link)
