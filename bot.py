import time
import config
from binance.client import Client
from datetime import datetime
from random import randint

client = Client(config.API_KEY, config.API_SECRET_KEY, testnet=True)

symbol = 'BTCUSDT'




def get_current_price(symbol):
    ticker = client.get_symbol_ticker(symbol=symbol)
    return float(ticker['price'])

def place_buy_order(symbol, quantity):
    order = client.order_market_buy(symbol = symbol, quantity = quantity)
    print(f"Buy order done: {order}")

def place_sell_order(symbol, quantity):
    order = client.order_market_sell(symbol= symbol, quantity = quantity)
    print(f"Sell order done: {order}")
    
def data_gathering():
    prices = []
    times = []
    i = 0
    for i in range(4):
        current_price = get_current_price(symbol=symbol)
        now = datetime.now().strftime("%H:%M:%S")
        
        print(f"Current price of {symbol}: {current_price}. Current time: {now}")
        
        prices.append(current_price)
        times.append(now)
            
        time.sleep(randint(1,7))
        
    return(prices, times)
