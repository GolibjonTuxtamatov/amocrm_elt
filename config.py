import requests
import json

with open('auth.json') as file:
    keys = json.load(file)

ENDPOINTS = {
    "leads": f"https://{keys['domain']}.amocrm.ru/api/v4/leads",
    "contacts": f"https://{keys['domain']}.amocrm.ru/api/v4/contacts",
    "companies": f"https://{keys['domain']}.amocrm.ru/api/v4/companies"
}

header = {
    "Authorization": f"Bearer {keys['token']}"
}


def get_all_data(name,url):
    all_data = []
    page = 1
    while True:
        respone = requests.get(url,headers=header,params={'page':page,'limit':250})
        if respone.status_code == 204:
            break

        page+=1

        data = respone.json()['_embedded'][name]
        if not data:
            break
        all_data.extend(data)

    return all_data
