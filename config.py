import json
import requests
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

with open ('auth.json', 'r') as file:
    data = json.load(file)


db_url = URL.create(
    drivername="postgresql+psycopg2",
    username=data['db_user'],
    password=data['db_password'],
    host=data['db_host'],     
    port=data['db_port'],        
    database=data['db_name'],
)

engine = create_engine(db_url)

ENDPOINTS = {
    "inventory": "https://smartup.merospharm.uz/b/anor/mxsx/mr/inventory$export",
    "legal_person": "https://smartup.merospharm.uz/b/anor/mxsx/mr/legal_person$export",
    "natural_person": "https://smartup.merospharm.uz/b/anor/mxsx/mr/natural_person$export",
    "order": "https://smartup.merospharm.uz/b/trade/txs/tdeal/order$export",
    "return": "https://smartup.merospharm.uz/b/anor/mxsx/mdeal/return$export",
    "cash_operation": "https://smartup.merospharm.uz/b/anor/mxsx/mkcs/cash_operation$export",
    "bank_operation": "https://smartup.merospharm.uz/b/anor/mxsx/mkcs/bank_operation$export",
    "product_group": "https://smartup.merospharm.uz/b/anor/mxsx/mr/product_group$export"
}


def get_header():
    return {
        'project_code' : data['project_code'],
        'filial_id': data['filial_id']
    }

def get_data(url, key):

    response = requests.get(
        url,
        auth=(data['username'], data['password']),
        headers= get_header()
    )
    raw = response.json()

    df = pd.json_normalize(raw[key])

    return df