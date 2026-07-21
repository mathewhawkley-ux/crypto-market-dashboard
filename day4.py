# Day 4 - Live API Data
# Mathew Hawkley - Coinbase Portfolio

import requests
import pandas as pd

#Step 1 - Define the URL
url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=gbp&order=market_cap_desc&per_page=20&page=1"

#Step 2 - Send the request
response = requests.get(url)

#step 3 - Convert to JSON
data = response.json()

#Step 4 - Extract the fields we want
coins = []
for coin in data:
    coins.append({
        "name": coin["name"],
        "symbol": coin["symbol"].upper(),
        "price_gbp": coin["current_price"],
        "market_cap": coin["market_cap"],
        'volume_24h': coin["total_volume"],
        'change_24h': coin["price_change_percentage_24h"],
    })

#Step 5 - Create a DataFrame
df = pd.DataFrame(coins)

#Step 6 - Display
print(df.to_string(index=False))
