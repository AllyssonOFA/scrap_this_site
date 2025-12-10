import requests, csv, time

SITE_URL = "https://www.scrapethissite.com/pages/ajax-javascript/?ajax=true&year="
CSV_FILE = "Datasets/oscar_winning.csv"

ano = 2010

with open(CSV_FILE, 'w') as csv_file:
    fieldsname = ['title', 'year', 'awards', 'nominations', 'best_picture']
    writer = csv.DictWriter(csv_file, fieldnames=fieldsname)
    writer.writeheader()

    while True:
        try:
            url = SITE_URL + str(ano)
            response = requests.get(url)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f'Error: {e}')
        
        json_response = response.json()

        if not json_response:
            break


        for movie in json_response:
            movie['title'] = movie['title'].strip()
            if 'best_picture' not in movie:
                movie['best_picture'] = False
            writer.writerow(movie)

        ano += 1
        time.sleep(1)




