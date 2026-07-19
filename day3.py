#Day 3 - Pandas + Dataframes
#Mathew Hawkley - Coinbase Portfolio

import pandas as pd

#Raw data as a dictionary
data = {
    'name': ['Bitcoin', 'Ethereum', 'Solana', 'Cardano', 'XRP'],
    'price': [45000, 2800, 150, 0.45, 0.52],
    'market_cap': [880000000000, 340000000000, 65000000000, 16000000000, 28000000000],
    'volume_24h': [28000000000, 14000000000, 3000000000, 800000000, 1200000000],
    'change_24h': [2.3, 1.1, -0.8, -1.2, 0.6]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Display it
print(df)

#Sort by market cap highest to lowest
df_sorted = df.sort_values('market_cap', ascending=False)
print('\n--- Ranked by Market Cap ---')
print(df_sorted)

#Filter for coins with positive 24h change
df_gainers = df[df['change_24h'] > 0]
print('\n--- 24hr gainers ---')
print(df_gainers)

#Add a new column - market cap in billions
df['market_cap_bn'] = df['market_cap'] / 1_000_000_000
print('\n--- With Market Cap in Billions ---')
print(df[['name', 'price', 'market_cap_bn', 'change_24h']])
