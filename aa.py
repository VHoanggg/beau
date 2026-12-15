from a2 import get_link
from a3 import get_text

url = "http://quotes.toscrape.com/scroll"
'''data = get_link(url)
print("Tiêu đề trang:", data["title"])
print("-" * 40)
for link in data["links"]:
    print(link)'''

text = get_text(url)
print(text)