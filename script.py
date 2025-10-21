import requests
import os
import csv
from dotenv import load_dotenv
load_dotenv()
from time import sleep


API_KEY = os.getenv("POLYGON_API_KEY")
LIMIT = 1000

url = f'https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={API_KEY}'

response = requests.get(url)
tickers = []

data = response.json()
for ticker in data['results']:
    tickers.append(ticker)

while 'next_url' in data:
    print('requesting next page', data['next_url'])
    response = requests.get(data['next_url']+f'&apiKey={API_KEY}')
    data = response.json()
    print(data)
    for ticker in data['results']:
        tickers.append(ticker)
    sleep(30) # API limit is 5/min  

print(len(tickers))

example_ticker = {
  'ticker': 'HRB',
  'name': 'H&R Block,Inc.', 
  'market': 'stocks', 
  'locale': 'us', 
  'primary_exchange': 'XNYS',
  'type': 'CS',
  'active': True, 
  'currency_name': 'usd', 
  'cik': '0000012659', 
  'composite_figi': 'BBG000BLDV98', 
  'share_class_figi': 'BBG001S5S031', 
  'last_updated_utc': '2025-10-21T06:06:34.474440654Z'
}

# write CSV with schema matching example_ticker
fieldnames = [
    'ticker',
    'name',
    'market',
    'locale',
    'primary_exchange',
    'type',
    'active',
    'currency_name',
    'cik',
    'composite_figi',
    'share_class_figi',
    'last_updated_utc',
]

csv_path = os.path.join(os.getcwd(), 'tickers.csv')
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for t in tickers:
        row = {}
        for fn in fieldnames:
            val = t.get(fn, '')
            if val is None:
                val = ''
            row[fn] = val
        writer.writerow(row)

print(f"Wrote {len(tickers)} tickers to {csv_path}")


