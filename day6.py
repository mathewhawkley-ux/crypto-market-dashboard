#Day6 - Crypto market dashboard
# Mathew Hawkley - Coinbase Portfolio

import pandas as pd
import requests

#step 1 - Define the URL
url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=20&page=1"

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
        "market_cap $bn": coin["market_cap"],
        'volume_24h': coin["total_volume"],
        'change_24h': coin["price_change_percentage_24h"],
    })


#Step 5 - Create a DataFrame
df = pd.DataFrame(coins)

# Sort before formatting
df_gainers = df.nlargest(5, 'change_24h')
df_losers = df.nsmallest(5, 'change_24h')

# Format gainers
df_gainers['price'] = df_gainers['price'].apply(lambda x: f"${x:,.2f}")
df_gainers['market_cap $bn'] = df_gainers['market_cap $bn'].apply(lambda x: f"${x/1_000_000_000:,.1f}bn")
df_gainers['volume_24h'] = df_gainers['volume_24h'].apply(lambda x: f"${x/1_000_000_000:,.1f}bn")
df_gainers['change_24h'] = df_gainers['change_24h'].apply(lambda x: f"+{x:.2f}%")
df_gainers.columns = ["Name", "Symbol", "Price ($)", "Market Cap", "Volume 24h", "Change 24h %"]

# Format losers
df_losers['price'] = df_losers['price'].apply(lambda x: f"${x:,.2f}")
df_losers['market_cap $bn'] = df_losers['market_cap $bn'].apply(lambda x: f"${x/1_000_000_000:,.1f}bn")
df_losers['volume_24h'] = df_losers['volume_24h'].apply(lambda x: f"${x/1_000_000_000:,.1f}bn")
df_losers['change_24h'] = df_losers['change_24h'].apply(lambda x: f"{x:.2f}%")
df_losers.columns = ["Name", "Symbol", "Price ($)", "Market Cap", "Volume 24h", "Change 24h %"]

#Step 6 - Format the price and market cap columns
df['price'] = df['price'].apply(lambda x: f"${x:,.2f}")
df['market_cap $bn'] = df['market_cap $bn'].apply(lambda x: f"${x/1_000_000_000:,.1f}bn")
df['volume_24h'] = df['volume_24h'].apply(lambda x: f"${x/1_000_000_000:,.1f}bn")
df['change_24h'] = df['change_24h'].apply(lambda x: f"+{x:.2f}%" if x > 0 else f"{x:.2f}%")

#Step 7 - Display the DataFrame without index
df.columns = ["Name", "Symbol", "Price ($)", "Market Cap", "Volume 24h", "Change 24h %"]
print(df.to_string(index=False))

# Step 8 - Top 5 gainers
print('\n--- Top 5 Gainers ---')
print(df_gainers.to_string(index=False))

# Step 9 - Top 5 losers
print('\n--- Top 5 Losers ---')
print(df_losers.to_string(index=False))

# Step 10 - Market Summary
print('\n--- Market Summary ---')
total_mcap = sum([coin["market_cap $bn"] for coin in coins])
avg_change = sum([coin["change_24h"] for coin in coins]) / len(coins)
print(f"Total Market Cap (Top 20): ${total_mcap/1_000_000_000_000:,.2f}tn")
print(f"Average 24h Change: {avg_change:+.2f}%")