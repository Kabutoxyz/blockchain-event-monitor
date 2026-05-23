#!/usr/bin/env python3
"""
Simple blockchain explorer
Checks gas prices from Etherscan API
"""
import requests
from datetime import datetime

def get_gas_price():
    """Get current Ethereum gas prices"""
    url = "https://api.etherscan.io/api"
    params = {
        'module': 'gastracker',
        'action': 'gasoracle'
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data['status'] == '1':
                result = data['result']
                
                print(f"\n⛽ Ethereum Gas Prices")
                print(f"Safe: {result['SafeGasPrice']} Gwei")
                print(f"Propose: {result['ProposeGasPrice']} Gwei")
                print(f"Fast: {result['FastGasPrice']} Gwei")
                return True
        print(f"❌ Error fetching gas prices")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print(f"🔍 Blockchain Explorer")
    print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    get_gas_price()
