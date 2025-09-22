import time
import hashlib
import hmac
import requests
import pandas as pd
import plotly.express as px
import os

API_KEY = 'YOUR_API_KEY'
API_SECRET = 'YOUR_API_SECRET'
BASE_URL = 'https://api-testnet.bybit.com'
# BASE_URL = 'https://api.bybit.com'  # Mainnet API REST endpoint

def get_signature(api_key, api_secret, timestamp, recv_window, query_string=''):
    param_str = str(timestamp) + api_key + str(recv_window) + query_string
    return hmac.new(
        api_secret.encode('utf-8'),
        param_str.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def get_tickers(category):
    endpoint = '/v5/market/tickers'
    params = f'category={category}'
    url = f'{BASE_URL}{endpoint}?{params}'
    timestamp = int(time.time() * 1000)
    recv_window = 5000

    signature = get_signature(API_KEY, API_SECRET, timestamp, recv_window, params)

    headers = {
        'X-BAPI-API-KEY': API_KEY,
        'X-BAPI-TIMESTAMP': str(timestamp),
        'X-BAPI-RECV-WINDOW': str(recv_window),
        'X-BAPI-SIGN': signature,
        'Content-Type': 'application/json'
    }

    response = requests.get(url, headers=headers)
    print("HTTP status:", response.status_code)
    print("Response JSON:", response.json())
    return response.json()

if __name__ == '__main__':
    data = get_tickers('linear')
    print("RAW API RESPONSE")
    print(data)

    if not data or 'result' not in data or 'list' not in data['result']:
        print('The required data is missing in the API response!')
    else:
        tickers = data['result']['list']
        print("TICKERS:")
        print(tickers)
        if not tickers:
            print("The ticker list is empty!")
        else:
            df = pd.DataFrame(tickers)
            print("DataFrame:")
            print(df.head())


            symbols = df['symbol']
            prices = pd.to_numeric(df['lastPrice'], errors='coerce')

            df['volume24h_num'] = pd.to_numeric(df['volume24h'], errors='coerce')
            df_top = df.sort_values('volume24h_num', ascending=False).head(20)

            fig = px.bar(
                df_top,
                x='symbol',
                y='lastPrice',
                hover_data=['volume24h', 'openInterest', 'markPrice'],
                title='Top 20 tickers by volume per day',
                labels={'symbol': 'TICKERS', 'lastPrice': 'LAST PRICE'}
            )
            fig.update_layout(xaxis_tickangle=-45)


            folder = 'charts'
            filename = 'chart.png'
            filepath = os.path.join(folder, filename)
            os.makedirs(folder, exist_ok=True)

            fig.write_image(filepath)
            print(f"Chart saved in file: {filepath}")


            fig.show()
