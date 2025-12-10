import csv, requests, time
from bs4 import BeautifulSoup

CSV_FILE = "Datasets/geonames.csv"
SITE_URL = "https://www.geonames.org/countries/"

try:
    request = requests.get(SITE_URL)
    request.raise_for_status()
except requests.RequestException as e:
    print(f'Error: {e}')

soup = BeautifulSoup(request.content, 'html.parser').find('table', id='countries')

if soup:
    table_header = soup.find_all('th')
    if table_header:
        fields_name = []
        for header in table_header:
            fields_name.append(header.get_text(separator=" "))

    with open(CSV_FILE, 'w') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields_name)
        writer.writeheader()

        table_rows = soup.find_all('tr')
        if table_rows:
            for row in table_rows:
                entries = row.find_all('td')

                if entries:
                    entry_list = []
                    for entry in entries:
                        entry_list.append(entry.get_text())
                    
                    writer.writerow(dict(zip(fields_name, entry_list)))

            time.sleep(1)