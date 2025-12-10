import csv, requests, time
from bs4 import BeautifulSoup

CSV_FILE = "Datasets/turtles.csv"
SITE_URL = "https://www.scrapethissite.com/pages/frames/?frame=i"

try:
    turtle_links = requests.get(SITE_URL)
    turtle_links.raise_for_status()
except requests.RequestException as e:
    print(f'Error: {e}')

soup = BeautifulSoup(turtle_links.content, 'html.parser')
anchors = soup.find_all('a', class_='btn')
if anchors:
    anchors_links = [f"https://www.scrapethissite.com{link.get('href')}" for link in anchors]
    

with open(CSV_FILE, 'w') as csv_file:
    headers = ['image_link','family_name', 'info']
    writer = csv.DictWriter(csv_file, fieldnames=headers)
    writer.writeheader()

    for link in anchors_links:
        try:
            response = requests.get(link)
            response.raise_for_status()
        except requests.RequestException as e:
             print(f"Error: {e}")
        
        soup = BeautifulSoup(response.content, 'html.parser')

        image_link = soup.find('img', class_='turtle-image')
        if image_link:
            image_link = image_link.get('src')
        
        name = soup.find('h3', class_='family-name')
        if name:
            name = name.get_text()
        
        info = soup.find('p', class_='lead')
        if info:
            info = info.get_text(strip=True, separator=" ")
        
         

        turtle_info = [image_link, name, info]

        writer.writerow(dict(zip(headers, turtle_info)))
        time.sleep(1)

        
