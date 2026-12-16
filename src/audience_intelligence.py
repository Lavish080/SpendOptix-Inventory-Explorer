
import pandas as pd

# Load enriched inventory
df = pd.read_csv(
    "data/processed/enriched_inventory.csv"
)
# Convert monthly users into numeric values
df["monthly_users"] = (
    df["monthly_users"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["monthly_users"] = pd.to_numeric(
    df["monthly_users"],
    errors="coerce"
)

# Different audience assumptions for different content types
audience_profiles = {
    "Sports": {
        "male": 65, "female": 30, "unknown": 5,
        "age": [22, 38, 23, 11, 6],
        "income": [18, 27, 30, 17, 8],
        "metro": 40
    },
    "News": {
        "male": 58, "female": 37, "unknown": 5,
        "age": [12, 28, 27, 19, 14],
        "income": [17, 25, 30, 18, 10],
        "metro": 35
    },
    "Entertainment": {
        "male": 48, "female": 47, "unknown": 5,
        "age": [25, 35, 22, 11, 7],
        "income": [15, 25, 32, 19, 9],
        "metro": 45
    },
    "Finance": {
        "male": 62, "female": 33, "unknown": 5,
        "age": [10, 30, 30, 18, 12],
        "income": [30, 30, 22, 12, 6],
        "metro": 55
    },
    "Education": {
        "male": 52, "female": 43, "unknown": 5,
        "age": [35, 30, 18, 10, 7],
        "income": [12, 23, 30, 22, 13],
        "metro": 35
    },
    "Utilities": {
        "male": 55, "female": 40, "unknown": 5,
        "age": [20, 30, 25, 15, 10],
        "income": [15, 25, 30, 20, 10],
        "metro": 40
    },
    "Default": {
        "male": 52, "female": 43, "unknown": 5,
        "age": [20, 30, 25, 15, 10],
        "income": [15, 25, 30, 20, 10],
        "metro": 35
    }
}

# Find the main audience profile
def get_profile(row):
    categories = str(row["content_category"]).split(", ")
    environment = row["environment"]

    # Prioritize specific content categories
    priority = [
        "Sports", "Finance", "Education",
        "News", "Entertainment", "Utilities"
    ]

    selected = next(
        (category for category in priority
         if category in categories),
        "Default"
    )

    profile = audience_profiles[selected].copy()

    # Slightly adjust CTV audience assumption
    if environment == "CTV":
        profile["metro"] = min(
            profile["metro"] + 5, 90
        )

    return profile

# Generate audience estimates
profiles = df.apply(get_profile, axis=1)

df["gender_male_pct"] = profiles.apply(lambda x: x["male"])
df["gender_female_pct"] = profiles.apply(lambda x: x["female"])
df["gender_unknown_pct"] = profiles.apply(lambda x: x["unknown"])

# Calculate audience counts
df["male_users"] = (
    df["monthly_users"] * df["gender_male_pct"] / 100
).round().astype("int64")

df["female_users"] = (
    df["monthly_users"] * df["gender_female_pct"] / 100
).round().astype("int64")

df["unknown_users"] = (
    df["monthly_users"] - df["male_users"] - df["female_users"]
)

# Age distribution
age_labels = [
    "18_24", "25_34", "35_44", "45_54", "55_plus"
]

for i, age in enumerate(age_labels):
    df[f"age_{age}_pct"] = profiles.apply(
        lambda x: x["age"][i]
    )

# Household income distribution
income_labels = [
    "premium", "upper_middle", "middle",
    "lower_middle", "value"
]

for i, income in enumerate(income_labels):
    df[f"income_{income}_pct"] = profiles.apply(
        lambda x: x["income"][i]
    )

# Metro reach
df["metro_share_pct"] = profiles.apply(
    lambda x: x["metro"]
)

df["metro_reach"] = (
    df["monthly_users"] *
    df["metro_share_pct"] / 100
).round().astype("int64")

# Audience affinities
def get_affinities(row):
    categories = str(row["content_category"])

    affinity_map = {
        "Sports": "Cricket fans, Sports enthusiasts",
        "News": "News followers, Current affairs readers",
        "Finance": "Investors, Finance enthusiasts",
        "Entertainment": "Movie buffs, Entertainment lovers",
        "Education": "Students, Exam aspirants",
        "Utilities": "Technology users, Utility seekers"
    }

    result = []

    for category, affinity in affinity_map.items():
        if category in categories:
            result.append(affinity)

    return ", ".join(result) if result else "General digital users"

df["affinities"] = df.apply(get_affinities, axis=1)

# Estimation transparency
df["audience_status"] = "Estimated"
df["audience_method"] = (
    "Content-category based demographic heuristic; "
    "not measured user-level data"
)
df["audience_confidence"] = "Low"

# Save final audience dataset
df.to_csv(
    "data/processed/audience_inventory.csv",
    index=False
)

print("Audience intelligence completed!")

print("\nAudience estimates:")
print(df[[
    "property_name",
    "gender_male_pct",
    "gender_female_pct",
    "gender_unknown_pct",
    "metro_share_pct",
    "metro_reach"
]].head(10).to_string(index=False))

print("\nTotal properties:", len(df))
print("Saved: data/processed/audience_inventory.csv")