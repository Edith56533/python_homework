# Task 3 

import json
import pandas as pd

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver=webdriver.Chrome(
service=ChromeService(ChromeDriverManager().install())
)
url="https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart"
driver.get(url)

book_entries=driver.find_elements(
    By.CSS_SELECTOR,
    "li.cp-search-result-item"
)
print("Number of books found:", len(book_entries))
results=[]
for book in book_entries:
    title=book.find_element(
        By.CSS_SELECTOR,
        "span.title-content"
    ).text
    author_elements=book.find_elements(
        By.CSS_SELECTOR,
        "a.author-link")
    authors=";".join(
        author.get_attribute("textContent").strip()
         for author in author_elements)
    format_div=book.find_element(
        By.CSS_SELECTOR,
        "div.cp-format-info"
    )
    format_year=format_div.find_element(
        By.CSS_SELECTOR,
        "span.display-info-primary"
    ).get_attribute("textContent").strip()
    book_data={
        "title": title,
        "authors": authors,
        "format_year": format_year
    }
    results.append(book_data)
df=pd.DataFrame(results)
print(df)
df.to_csv("assignment8/get_books.csv", index=False)
with open("assignment8/get_books.json", "w") as json_file:
    json.dump(results, json_file, indent=4)
driver.quit()