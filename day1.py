#Day 1 - Python basics
#Mathew Hawkley - Coinbase Portfolio

#Variables
name = 'Mathew'
coin = 'Bitcoin'
price_bought = 20000.0
price_now = 45000.0
is_profitable = True

# Print with f-strings
print(f'Trader: {name}')
print(f"Coin: {coin}")
print(f"Bought at: £{price_bought}")
print(f"Current price: £{price_now}")
print(f"Profitable: {is_profitable}")

#Function - calculate return
def calculate_return(buy_price, sell_price):
    gain = sell_price - buy_price
    percentage = (gain / buy_price * 100)
    return percentage

#Call the function
result = calculate_return(price_bought, price_now)
print(f"Return on {coin}: {result}%")

#Dictionary of coins and prices
prices = {
    'Bitcoin': 45000.0,
    'Ethereum': 2800.0,
    'Solana': 150.0
}
#Loop through and print each one
print('\n--- Portfolio ---')
for coin_name, coin_price in prices.items():
    print(f'{coin_name}: £{coin_price}')
