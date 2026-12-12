import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://en.wikipedia.org/wiki/Solar_storm"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Find all hyperlinks
links = soup.find_all("a", href=True)
data = []

# Store the hyperlink text and its URL
for i, link in enumerate(links, 1):
    text = link.get_text(strip=True)
    href = urljoin(url, link["href"])
    data.append([i, text, href])

df = pd.DataFrame(data, columns=["sl.no", "hyperlink tag", "link"])

print(df)