# Bybit REST API Connector

Python script for connecting to Bybit cryptocurrency exchange REST API to fetch market data and create visualizations.

## Features

- Secure authentication with API key and secret
- Fetch real-time market ticker data
- Generate interactive charts for top trading pairs
- Support for both testnet and mainnet environments
- Data export and visualization capabilities

## Prerequisites

### Python Dependencies

```bash
pip install requests pandas plotly hashlib hmac time
```

### Required Packages
- `requests` - HTTP requests to Bybit API
- `pandas` - Data manipulation and analysis
- `plotly` - Interactive chart generation
- `hashlib` - Cryptographic hashing for signature
- `hmac` - Hash-based message authentication
- `time` - Timestamp generation

## Setup

### 1. Get API Credentials

1. Register at [Bybit](https://www.bybit.com) or [Bybit Testnet](https://testnet.bybit.com)
2. Navigate to API Management
3. Create new API key with permissions:
   - Read access to market data
   - No trading permissions required for this script

### 2. Configure API Credentials

Replace placeholder values in the script:

```python
API_KEY = 'YOUR_ACTUAL_API_KEY_HERE'
API_SECRET = 'YOUR_ACTUAL_API_SECRET_HERE'
```

**⚠️ Security Warning:** Never commit API credentials to version control. Use environment variables in production:

```python
import os
API_KEY = os.getenv('BYBIT_API_KEY')
API_SECRET = os.getenv('BYBIT_API_SECRET')
```

### 3. Choose Environment

**Testnet (recommended for testing):**
```python
BASE_URL = 'https://api-testnet.bybit.com'
```

**Mainnet (live trading data):**
```python
BASE_URL = 'https://api.bybit.com'
```

## Usage

### Basic Execution

```bash
python bybit_connector.py
```

### Expected Output

1. **HTTP Status Code**: Connection status
2. **Raw API Response**: Complete JSON response from Bybit
3. **Processed Data**: Formatted ticker information
4. **Interactive Chart**: Bar chart of top 20 trading pairs by volume
5. **Chart File**: Saved visualization in `charts/chart.png`

### Sample Output Structure

```
HTTP status: 200
Response JSON: {'retCode': 0, 'retMsg': 'OK', 'result': {...}}
RAW API RESPONSE
DataFrame:
   symbol    lastPrice    volume24h    ...
0  BTCUSDT   43250.5     1234567.89   ...
1  ETHUSDT   2890.12     987654.32    ...
...
```

## API Endpoints

### Current Implementation
- **Endpoint**: `/v5/market/tickers`
- **Category**: `linear` (USDT perpetual contracts)
- **Method**: GET
- **Authentication**: Required

### Available Categories
- `linear` - USDT perpetual contracts
- `inverse` - Inverse perpetual contracts  
- `option` - Options contracts
- `spot` - Spot trading pairs

## File Structure

```
project/
├── bybit_connector.py    # Main script
├── charts/               # Generated visualizations
│   └── chart.png        # Latest chart output
└── README.md            # This file
```

## Data Fields

The script processes these ticker fields:

| Field | Description |
|-------|-------------|
| `symbol` | Trading pair symbol (e.g., BTCUSDT) |
| `lastPrice` | Most recent trading price |
| `volume24h` | 24-hour trading volume |
| `openInterest` | Current open interest |
| `markPrice` | Mark price for perpetual contracts |

## Error Handling

### Common Issues

**Authentication Errors (403)**
- Verify API key and secret are correct
- Check API key permissions
- Ensure timestamp is synchronized

**Rate Limiting (429)**
- Reduce request frequency
- Implement exponential backoff

**Network Errors**
- Check internet connection
- Verify Bybit API status
- Try switching between testnet/mainnet

### Debug Information

The script provides detailed logging:
- HTTP status codes
- Complete API responses
- Data processing steps
- Error messages

## Security Best Practices

1. **Never hardcode credentials** in production code
2. **Use environment variables** for sensitive data
3. **Restrict API permissions** to minimum required
4. **Monitor API usage** to detect unusual activity
5. **Rotate API keys** regularly

## Limitations

- **Read-only access**: Script only fetches market data
- **Rate limits**: Subject to Bybit API rate limits
- **Testnet data**: Testnet may have limited or simulated data
- **Dependencies**: Requires internet connection and valid API credentials

## Troubleshooting

### Empty Data Response
```python
if not data or 'result' not in data:
    print('Check API credentials and network connection')
```

### Chart Generation Issues
- Ensure `plotly` is installed correctly
- Check if `charts` directory has write permissions
- Verify data contains valid numeric values

### Signature Errors
- Verify system clock is synchronized
- Check API key format and encoding
- Ensure no extra whitespace in credentials

## License

MIT License

Copyright (c) 2024

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Disclaimer

Trading cryptocurrencies involves substantial risk. This tool is for data analysis only and should not be used for automated trading decisions. Always conduct your own research and risk assessment.