import pandas as pd

df = pd.read_csv("raw_data/qr/phishing_site_urls.csv")

# Select correct columns
df = df[["URL","Label"]]

# Normalize
df["URL"] = df["URL"].astype(str).str.lower()

# Save
df.to_csv("processed_data/qr_clean.csv", index=False)

print("✅ QR preprocessing done")
