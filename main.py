import requests
import smtplib
from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv
load_dotenv()
MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_APP_PASSWORD")
print("Welcome to the Amazon Price Tracker!")
url = input("Paste the Amazon product link here: ")

target_input = input("What is your target price? (e.g. 150000) KES ")
TARGET_PRICE = float(target_input)
my_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1"
}

response = requests.get(url, headers=my_headers)
soup = BeautifulSoup(response.text, "html.parser")
# print(f"Status Code: {response.status_code}")

with open("amazon_page.html", "w", encoding="utf-8") as file:
    file.write(response.text)

price_element = soup.find(name="span", class_="a-price-whole")

if price_element:
    raw_price = price_element.getText()
    # print(f"Raw text found: {raw_price}")
    
    cleaned_price = raw_price.replace(",", "").replace(".", "")
    
    final_price = float(cleaned_price)
    # print(f"The price is: {final_price}")
    if final_price<TARGET_PRICE:
        message=f"Subject: Amazon Price Drop Alert!\n\nYour tracked item is now KES {final_price}!\nBuy it now: {url}"
        with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL,password=MY_PASSWORD)
            connection.sendmail(from_addr=MY_EMAIL,to_addrs="Joekings377@gmail.com",msg=message.encode("UTF-8"))
            print("Price drop detected")
else:
    print("Could not find the price tag.")