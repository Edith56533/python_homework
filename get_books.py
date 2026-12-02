# Task 3 

import json
from shlex import join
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
    print(title)
    authors=book.find_element(
        By.CSS_SELECTOR,
        "span.author-content"
    ).text
author_elements=book.find_elements(
    By.CSS_SELECTOR,
    "a.author-link")
authors=";",join(
    author.text for author in author_elements
)
print(title)
print(authors)

driver.quit()