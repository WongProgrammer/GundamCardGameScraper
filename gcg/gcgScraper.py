import requests
from bs4 import BeautifulSoup
import time
import json
import re

#function to format number to with leading zeros
def format_number(number):
    return str(number).zfill(3)

data_array = []
sets = ["GD01", "GD02", "GD03"] #modify this when new sets are released
for set_code in sets:
    for counter in range(0, 5):
        counter_text = format_number(counter + 1)
        print(f"Counter Text: {counter_text}")
        url = f"https://www.gundam-gcg.com/en/cards/detail.php?detailSearch={set_code}-{counter_text}"
        print(f"Scraping URL: {url}")

        response = requests.get(url)

        if response.status_code != 200:
            raise Exception(f"Failed to load page: {response.status_code}")

        # Parse HTML content
        soup = BeautifulSoup(response.text, "html.parser")
        try:
            name = soup.find("h1", class_="cardName").get_text(strip=True)

            card_number = soup.find("div", class_="cardNo").get_text(strip=True)

            rarity = soup.find("div", class_="rarity").get_text(strip=False).strip()

            image_url = soup.find("div", class_="cardImage").find("img")["src"]

            # Find all Data Titles
            links = soup.find_all("dl", class_=re.compile(r"^dataBox"))

            card_dict = {
                "name": name,
                "card_number": card_number,
                "rarity": rarity,
                "image_url": f"https://www.gundam-gcg.com/en{image_url.strip('..')}"
            }
            
            for link in links:
                link_title = link.find("dt", class_=re.compile(r"^dataTit")).get_text(strip=True)
                link_data = link.find("dd", class_=re.compile(r"^dataTxt")).get_text(strip=True)
                link_dict = {link_title: link_data}
                card_dict.update(link_dict)

            data_array.append(card_dict)
            time.sleep(3)  
        except:
            break
    

for item in data_array:
    print(item)

with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data_array, f, ensure_ascii=False, indent=4)



