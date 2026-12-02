# Task 6

import pandas as pd
from time import sleep

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver=webdriver.Chrome(
service=ChromeService(ChromeDriverManager().install())
)

url="https://owasp.org/Top10/2025/"
driver.get(url)
sleep(2)
vulnerability_elements=driver.find_elements(
    By.XPATH,
    "//ol//li/a"
)

results=[]
for vulnerability in vulnerability_elements:
   title=vulnerability.text
   href=vulnerability.get_attribute("href")

   vulnerability_data={
         "title": title,
         "href": href
    }
   results.append(vulnerability_data)
print("Vulnerabilities found:", len(vulnerability_elements))

df=pd.DataFrame(results)
df.to_csv("assignment8/owasp_top_10.csv", index=False)
driver.quit()
