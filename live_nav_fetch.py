
import pandas as pd
import requests
import os

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

nav_data = pd.DataFrame(data["data"])

nav_data["date"] = pd.to_datetime(
    nav_data["date"],
    format="%d-%m-%Y"
)

os.makedirs("data/raw", exist_ok=True)

nav_data.to_csv(
    "data/raw/hdfc_top_100_direct_nav.csv",
    index=False
)

print("NAV data fetched successfully!")
print("Total records:", nav_data.shape[0])
print(nav_data.head())

import pandas as pd
import requests
import os

funds = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

os.makedirs("data/raw", exist_ok=True)

for fund_name, scheme_code in funds.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    nav_data = pd.DataFrame(data["data"])

    nav_data["date"] = pd.to_datetime(
        nav_data["date"],
        format="%d-%m-%Y"
    )

    filename = f"data/raw/{fund_name}_nav.csv"

    nav_data.to_csv(filename, index=False)

    print(f"{fund_name}: {len(nav_data)} records saved")

print("All five NAV datasets fetched successfully!")


