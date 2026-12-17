from bs4 import BeautifulSoup
import pandas as pd
from playwright.sync_api import sync_playwright

url = "https://www.amazon.eg/s?k=phone"
html = None

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    response = page.goto(url)

    if response and response.ok:
        print(page.title())
        html = page.content()
    else:
        print("Failed to load:", response.status if response else "no response")

    browser.close()

soup=BeautifulSoup(html,"html.parser")
conts=soup.select(".puis-card-container")
items=[]
for cont in conts:
    items.append({"names":cont.select("h2 span" )[0].text})
    items.append({"price": cont.select(".a-price-whole")[0].text})
print(len(conts))
print(items)
df=pd.DataFrame(items)
df.to_csv("phones.csv")
