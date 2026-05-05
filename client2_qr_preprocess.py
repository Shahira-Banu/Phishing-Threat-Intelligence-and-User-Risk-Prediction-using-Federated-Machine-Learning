import pandas as pd

df = pd.read_csv("../client_1/raw_data/qr/phishing_site_urls.csv")

df = df[["URL","Label"]]
df["URL"] = df["URL"].astype(str).str.lower()

df.to_csv("data/qr_clean.csv", index=False)

print("Client-2 QR preprocess done")
