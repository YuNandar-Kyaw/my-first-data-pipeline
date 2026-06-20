import csv
from datetime import datetime
import requests

#API_KEY = "YOUR_API_KEY"

def extract_data():
    url = 'https://open.er-api.com/v6/latest/USD'
    #headers = {"x-access-token" : API_KEY}

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        print(f"can't download. Error Code: {response.status_code}")
        return None

def transform_data(raw_data):
    if not raw_data:
        return None
    timestamp = raw_data.get("time_last_update_unix")
    if timestamp is not None :
        readable_time = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
         #date
    else:
        readable_time = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S") 

    rates = raw_data.get("rates", {})
    mmk_rate = rates.get("MMK")
    thb_rate = rates.get("THB")
    aed_rate = rates.get("AED")
    sgd_rate = rates.get("SGD")

    cleaned_data = {
        "updated_at" : readable_time,
        "base_currency" : "USD",
        "to_mmk" : mmk_rate,
        "to_thb" : thb_rate,
        "to_aed" : aed_rate,
        "to_sgd" : sgd_rate
    }
    return cleaned_data

def load_data(cleaned_data, filename = "currency_rates.csv"):
    if not cleaned_data:
        return
    
    with open(filename, mode='a', newline="",encoding='utf-8') as file :
        writer = csv.DictWriter(file,fieldnames=cleaned_data.keys())

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(cleaned_data)
    print("successful!")  

if __name__ == '__main__':
    print("downloading now")
    raw_json = extract_data()
    final_data = transform_data(raw_json)
    load_data(final_data)