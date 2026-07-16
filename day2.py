#Day 2 - Control Flow
#Mathew Hawkley - Coinbase Portfolio

#If/else - is the trade profitable
buy_price = 20000.0
current_price = 45000.0

if current_price > buy_price:
    print('Trade is profitable')
elif current_price == buy_price:
    print ('Trade is break even')
else:
    print('Trade is at a loss')
    
#Loop with logic - check each coin in portfolio
portfolio = [
        ('Bitcoin', 20000.0, 45000.0),
        ('Ethereum', 1500.0, 2800.0),
        ('Solana', 200.0, 150.0)
    ]

print('\n--- Portfolio check ---')
for coin, bought, now in portfolio:
    if now > bought:
        status = 'profit'
    else:
        status = 'loss'
    change = ((now - bought) / bought) * 100
    print(f'{coin}: {status} ({change:.1f}%)')

# Function with logic
def risk_level(change_pct):
    if change_pct > 50:
        return 'High risk / High reward'
    elif change_pct > 0:
        return 'Moderate'
    else:
        return 'In the red'
    
print('\n--- Risk assessment ---')
for coin, bought, now in portfolio:
    change = ((now - bought) / bought) * 100
    risk = risk_level(change)
    print(f'{coin}: {risk}')

        