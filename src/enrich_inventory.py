
import pandas as pd
import os

# Load the original dataset
df = pd.read_csv("data/inventory.csv", sep="\t")

# Clean names
df["property_name"] = df["property_name"].astype(str).str.strip()

# Standardize names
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
df["type"] = df["type"].str.strip().str.upper()

# Property information
profiles = {
    "JioHotstar": ("Sports, Entertainment, Kids", "Hindi, English, Tamil, Telugu, Kannada, Malayalam, Bengali, Marathi", "Android, iOS, Web"),
    "DramaBox - Stream Drama Shorts": ("Entertainment", "Hindi, English", "Android, iOS"),
    "Aaj Tak": ("News", "Hindi", "Android, iOS, Web"),
    "ZEE5": ("Entertainment, Movies, Regional, Kids", "Hindi, English, Tamil, Telugu, Kannada, Malayalam, Bengali, Marathi", "Android, iOS, Web"),
    "Viki: Asian Dramas & Movies": ("Entertainment", "English", "Android, iOS, Web"),
    "JioTV+": ("Entertainment, News, Sports", "Hindi, English, Tamil, Telugu", "Android, Web"),
    "Sun NXT": ("Entertainment, Movies, Regional", "Tamil, Telugu, Kannada, Malayalam", "Android, iOS, Web"),
    "Plex: Find Movies & TV Shows": ("Entertainment, Movies", "English", "Android, iOS, Web"),
    "Soda Reels - Drama & show": ("Entertainment", "Hindi, English", "Android, iOS"),
    "Fun Drama - Watch Short Dramas": ("Entertainment", "Hindi, English", "Android, iOS"),
    "Coolita Channel": ("Entertainment", "English", "CTV/Smart TV"),
    "Browser TV Web - BrowseHere": ("Utilities", "English", "CTV/Smart TV"),
    "TCL Channel": ("Entertainment", "English", "CTV/Smart TV"),
    "Jio Setup Box": ("Entertainment, News, Sports", "Hindi, English", "CTV/Smart TV"),
    "Xiaomi TV+: Watch Live TV": ("Entertainment, News", "Hindi, English", "CTV/Smart TV"),
    "Samsung TV Plus": ("Entertainment, News, Sports", "Hindi, English", "CTV/Smart TV"),
    "MovieArk: Stream Movies & Live": ("Entertainment, Movies", "English", "CTV/Smart TV"),
    "moneycontrol.com": ("Finance, News", "English, Hindi", "Web"),
    "newsbytesapp.com": ("News", "English", "Web"),
    "cricbuzz.com": ("Sports", "English, Hindi", "Web"),
    "navbharattimes.indiatimes.com": ("News", "Hindi", "Web"),
    "learncbse.in": ("Education", "English, Hindi", "Web"),
    "hindustantimes.com": ("News", "English, Hindi", "Web"),
    "livehindustan.com": ("News", "Hindi", "Web"),
    "jagran.com": ("News", "Hindi", "Web"),
    "eenadu.net": ("News, Regional", "Telugu", "Web"),
    "aajtak.in": ("News", "Hindi", "Web")
}

# Create derived fields
df["content_category"] = df["property_name"].map(
    lambda x: profiles.get(x, ("News", "", ""))[0]
)

df["languages"] = df["property_name"].map(
    lambda x: profiles.get(x, ("", "English", ""))[1]
)

df["platform"] = df["property_name"].map(
    lambda x: profiles.get(x, ("", "", "Web"))[2]
)

# Environment comes from the original inventory type
environment_mapping = {
    "OTT": "OTT",
    "CTV": "CTV",
    "APP": "App",
    "WEB": "Web/mWeb"
}

df["environment"] = df["type"].map(environment_mapping)

# Media type estimation
def get_media_type(row):
    if row["type"] in ["OTT", "CTV"]:
        return "Video"
    if "Sports" in row["content_category"]:
        return "Display, Video"
    return "Display"

df["media_type"] = df.apply(get_media_type, axis=1)

# Geography assumption
# Geography estimates based on property type and audience profile
def assign_geography(row):
    name = str(row["property_name"]).lower()
    category = str(row["content_category"]).lower()

    if any(word in name for word in [
        "moneycontrol", "cricbuzz", "zee5",
        "hotstar", "sony", "samsung"
    ]):
        return "Top 8 metros"

    if any(word in name for word in [
        "eenadu", "sun nxt", "navbharat",
        "livehindustan", "jagran"
    ]):
        return "National"

    return "National"

df["geography"] = df.apply(assign_geography, axis=1)
# Estimate floor CPM at 70% of rate card CPM
df["floor_cpm_inr"] = (df["cpm_inr"] * 0.70).round(2)

# Transparency fields
df["derived_status"] = "Estimated"
df["estimation_method"] = (
    "Property category and service type based heuristic"
)
df["confidence_level"] = "Medium"

# Save enriched dataset
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/enriched_inventory.csv",
    index=False
)

print("Inventory enrichment completed!")
print("Total records:", len(df))
print("\nEnriched dataset:")
print(df[[
    "property_name",
    "environment",
    "platform",
    "media_type",
    "content_category",
    "languages",
    "floor_cpm_inr"
]].head(10).to_string(index=False))

print("\nSaved: data/processed/enriched_inventory.csv")