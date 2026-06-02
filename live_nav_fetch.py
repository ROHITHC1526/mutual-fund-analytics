import requests
import pandas as pd

codes = [125497,119551,120503,118632,119092,120841]

for code in codes:
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        df = pd.DataFrame(data["data"])

        df.to_csv(
            f"data/raw/{code}_nav.csv",
            index=False
        )

        print(f"{code} saved")