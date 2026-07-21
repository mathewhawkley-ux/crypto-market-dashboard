# Day 5 - Data formatting
# Mathew Hawkley - Coinbase Portfolio

import pandas as pd
import requests

#step 1 - Define the URL
url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=gbp&order=market_cap_desc&per_page=20&page=1"

#step 2 - Send the request
response = requests.get(url)

#step 3 - Convert to JSON
data = response.json()

#Step 4 - Extract the fields we want
coins = []
for coin in data:
    coins.append({
        "name": coin["name"],
        "token": coin["symbol"].upper(),
        "price": coin["current_price"],
        "market_cap £bn": coin["market_cap"],
        'volume_24h': coin["total_volume"],
        'change_24h': coin["price_change_percentage_24h"],
    })


#Step 5 - Create a DataFrame
df = pd.DataFrame(coins)

#Step 6 - Format the price and market cap columns
df['price'] = df['price'].apply(lambda x: f"£{x:,.2f}")
df['market_cap £bn'] = df['market_cap £bn'].apply(lambda x: f"£{x/1_000_000_000:,.1f}bn")
df['volume_24h'] = df['volume_24h'].apply(lambda x: f"£{x/1_000_000_000:,.1f}bn")
df['change_24h'] = df['change_24h'].apply(lambda x: f"+{x:.2f}%" if x > 0 else f"{x:.2f}%")

#Step 7 - Display the DataFrame without index
df.columns = ["Name", "Symbol", "Price (£)", "Market Cap", "Volume 24h", "Change 24h %"]
print(df.to_string(index=False))