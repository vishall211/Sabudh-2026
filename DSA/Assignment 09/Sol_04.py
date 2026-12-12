from pathlib import Path
import requests
import pandas as pd
from io import StringIO

url = "https://www.screener.in/screens/92669/best-long-term-stocks/"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)

if response.status_code == 200:

    # Extract the table from the first page
    df = pd.read_html(StringIO(response.text))[0]

    # Save the table as a CSV file
    path = Path(__file__).parent / "stocks.csv"
    df.to_csv(path, index=False)

    print(df)
    print("\nCSV file saved successfully.")

else:
    print("Failed to fetch webpage:", response.status_code)