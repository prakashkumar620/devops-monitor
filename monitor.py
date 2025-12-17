import requests
from datetime import datetime

def run_monitor():
    print(f"--- DevOps Monitor Scan: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")
    
    # Read the websites from the text file
    with open('websites.txt', 'r') as f:
        sites = [line.strip() for line in f if line.strip()]

    for url in sites:
        try:
            # Send a request with a 5-second timeout
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"✅ SUCCESS: {url} is UP (Status: 200)")
            else:
                print(f"⚠️ WARNING: {url} returned Status {response.status_code}")
        except Exception as e:
            print(f"❌ FAILURE: {url} is DOWN or invalid!")

if __name__ == "__main__":
    run_monitor()