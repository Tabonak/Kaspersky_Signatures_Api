import requests
from bs4 import BeautifulSoup as bs
import pandas as pd
from datetime import datetime


start_time = datetime.now()

url = "https://threats.kaspersky.com/ru/wp-admin/admin-ajax.php"

data = []

for d in range (0,54):
    body = {
        'action': 'infinite_scroll',
        'page_no': d,
        'post_type': 'threat',
        'template': 'row_threat4archive'
    }

    r = requests.post(url=url, data=body)

    bs1 = bs(r.text,'lxml')
    for list in range(0, 30):
        threats = bs1.findAll('a', class_='gtm_threats_malware')[list]
        threat_name = threats.text.strip()
        threat_link = threats.get('href')
        # описание каждой сигнатуры
        r2 = requests.get(url=threat_link)
        bs2 = bs(r2.text, 'lxml')
        try:
            possible_indexes = [1, 2, 3, 4, 5]
            for index in possible_indexes:
                threat_description = bs2.find('div', class_='wrapper').find('div', class_='big_row big_content').find('table', class_='table_informations table_informations_ugrozy').findAll('tr', class_='line_info')[index].find('td', class_= 'cell_two').find('p')
                print(threat_description)
                if threat_description:
                    data.append({'Наименование угрозы': threat_name, 'Ссылка на описание': threat_link, 'Описание': threat_description.get_text(strip=True)})
                    break
        except:
            pass

print(data)
df = pd.DataFrame(data)


df.to_excel('threats.xlsx', index=False)

print(datetime.now() - start_time)
