import requests

def get_xau_price():
    url = "https://query1.finance.yahoo.com/v7/finance/quote?symbols=XAUUSD=X"
    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        price = data["quoteResponse"]["result"][0]["regularMarketPrice"]
        return round(float(price), 2)
    except:
        return None