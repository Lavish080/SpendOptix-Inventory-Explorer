
import pandas as pd
import os

# 1. Load the original dataset
input_file = "data/inventory.csv"

df = pd.read_csv(input_file, sep="\t")
print("Original Dataset:")
print(df.head())

# 2. Clean property names
df["property_name"] = (
    df["property_name"]
    .astype(str)
    .str.strip()
)

# 3. Standardize property name variations
name_mapping = {
    "Hindi News:Aaj Tak Live TV App": "Aaj Tak",
    "Jiotv+": "JioTV+",
    "JioTV+: LiveTV & OTTs": "JioTV+",
    "ZEE5: Movies, TV Shows, Series": "ZEE5",
    "Sun NXT - Live TV & Movies": "Sun NXT",
    "SAMSUNG TV PLUS": "Samsung TV Plus",
    "TCL CHANNEL": "TCL Channel"
}

df["property_name"] = df["property_name"].replace(name_mapping)

# 4. Convert CPM into numeric values
df["cpm_inr"] = pd.to_numeric(
    df["cpm_inr"], errors="coerce"
)

# 5. Convert monthly users into numeric values
df["monthly_users"] = (
    df["monthly_users"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["monthly_users"] = pd.to_numeric(
    df["monthly_users"], errors="coerce"
)

# 6. Standardize environment type
df["type"] = df["type"].str.strip().str.upper()

# 7. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 8. Check duplicate properties
duplicates = df[
    df.duplicated(
        subset=["property_name", "type"],
        keep=False
    )
]

print("\nDuplicate Records:")
print(duplicates)

# 9. Flag unusual CPM values
type_median = df.groupby("type")["cpm_inr"].transform("median")

df["cpm_flag"] = "Normal"

df.loc[
    df["cpm_inr"] > type_median * 1.5,
    "cpm_flag"
] = "Review - High CPM"

df.loc[
    df["cpm_inr"] <= 0,
    "cpm_flag"
] = "Invalid CPM"

# 10. Check invalid audience values
df["data_quality_flag"] = "Valid"

df.loc[
    df["monthly_users"].isna() |
    (df["monthly_users"] <= 0),
    "data_quality_flag"
] = "Review - Invalid Audience"

# 11. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/cleaned_inventory.csv",
    index=False
)

print("\nCleaning Completed!")
print("Total Properties:", len(df))
print("Total Missing Values:", df.isnull().sum().sum())
print("Cleaned dataset saved successfully.")