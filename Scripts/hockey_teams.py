import csv, requests, time
from bs4 import BeautifulSoup

page = 1

CSV_FILE = "Datasets/hockey_teams.csv"
SITE_URL = f"https://www.scrapethissite.com/pages/forms/"

def check_if_numeric(value: str):
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value

with open(CSV_FILE,'w') as csv_file:
    header_read = False    
    
    while True:
        try:
            url = f"https://www.scrapethissite.com/pages/forms/?page_num={str(page)}&per_page=100"
            req = requests.get(url)
            req.raise_for_status()
        except requests.RequestException as e:
            print(f'Error: {e}')
            break
    
        soup = BeautifulSoup(req.content, 'html.parser')

        if not header_read:
            headers = soup.find_all('th')
            if headers:
                headers_list = [header.get_text(strip=True) for header in headers]
                writer = csv.DictWriter(csv_file, fieldnames=headers_list)
                writer.writeheader()
                header_read = True
        
        teams_rows = soup.find_all('tr', class_='team')
        if not teams_rows:
            break
        
        for team_row in teams_rows:
            row_data = [check_if_numeric(td.get_text(strip=True)) for td in team_row.find_all()]
            writer.writerow(dict(zip(headers_list, row_data)))
        
        

        page +=1
        time.sleep(1)
            


