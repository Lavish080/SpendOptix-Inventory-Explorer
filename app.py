import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="SpendOptix | Inventory Explorer", page_icon="📊", layout="wide")

# ---------- Styling ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=DM+Sans:wght@400;500;600;700&display=swap');

    :root {
        --ink: #0b1422;
        --surface: #101d31;
        --raised: #162a45;
        --line: #243a5a;
        --text: #e6edf7;
        --muted: #8fa3bf;
        --teal: #35d0ba;
        --amber: #f2b84b;
    }

    /* Base */
    .stApp {
        background:
            radial-gradient(900px 420px at 85% -80px, rgba(53,208,186,.10), transparent 70%),
            radial-gradient(700px 380px at -10% 10%, rgba(80,120,200,.10), transparent 70%),
            var(--ink);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }
    h1, h2, h3, h4 {font-family: 'Bricolage Grotesque', 'DM Sans', sans-serif; letter-spacing: -.01em; color: var(--text);}
    [data-testid="stHeader"] {background: transparent;}
    footer {visibility: hidden;}
    .block-container {padding-top: 1.6rem; padding-bottom: 2.5rem; max-width: 1500px;}
    hr {border-color: var(--line) !important;}
    [data-testid="stCaptionContainer"], .stCaption {color: var(--muted) !important;}

    /* Hero */
    .hero {
        position: relative; overflow: hidden;
        padding: 1.7rem 1.9rem; border-radius: 14px; margin-bottom: 1.1rem;
        background: linear-gradient(180deg, #14263f, #0f1c30);
        border: 1px solid var(--line);
        border-left: 4px solid var(--teal);
    }
    .hero::before {
        content: ""; position: absolute; inset: 0; pointer-events: none;
        background-image:
            linear-gradient(rgba(53,208,186,.08) 1px, transparent 1px),
            linear-gradient(90deg, rgba(53,208,186,.08) 1px, transparent 1px);
        background-size: 34px 34px;
        -webkit-mask-image: linear-gradient(90deg, transparent 35%, #000);
        mask-image: linear-gradient(90deg, transparent 35%, #000);
    }
    .hero h1, .hero p {position: relative;}
    .hero h1 {font-size: 2rem; font-weight: 700; margin: 0 0 .35rem 0; color: #fff;}
    .hero p {margin: 0; color: var(--muted); font-size: 1rem;}

    /* Metrics */
    div[data-testid="stMetric"] {
        background: var(--surface); border: 1px solid var(--line);
        border-left: 3px solid var(--teal);
        padding: 16px 18px; border-radius: 12px;
    }
    div[data-testid="stMetricLabel"] {color: var(--muted);}
    div[data-testid="stMetricValue"] {
        font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700;
        font-variant-numeric: tabular-nums; color: #fff;
    }
    .section-note {color: var(--muted); font-size: .9rem; margin-top: -.35rem;}

    /* Sidebar */
    section[data-testid="stSidebar"] {background: #0d192b; border-right: 1px solid var(--line);}
    section[data-testid="stSidebar"] h1 {font-size: 1.35rem;}

    /* Tabs */
    div[data-testid="stTabs"] button[role="tab"] {font-weight: 600; color: var(--muted);}
    div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {color: var(--teal);}
    div[data-testid="stTabs"] [role="tablist"] {border-bottom: 1px solid var(--line);}

    /* Expanders */
    div[data-testid="stExpander"] details {
        background: var(--surface); border: 1px solid var(--line); border-radius: 12px;
    }
    div[data-testid="stExpander"] summary {font-weight: 600;}

    /* Inputs */
    div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, div[data-baseweb="textarea"] {
        background: var(--raised) !important; border-color: var(--line) !important; border-radius: 8px !important;
    }
    div[data-baseweb="tag"] {background: rgba(53,208,186,.16) !important; border-radius: 6px;}
    div[data-baseweb="tag"] span {color: var(--teal) !important;}

    /* Buttons */
    div.stButton > button, div.stDownloadButton > button {
        border-radius: 8px; font-weight: 600;
        background: var(--raised); color: var(--text); border: 1px solid var(--line);
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        border-color: var(--teal); color: var(--teal);
    }

    /* Tables, alerts, charts */
    div[data-testid="stDataFrame"] {border: 1px solid var(--line); border-radius: 12px; overflow: hidden;}
    div[data-testid="stAlert"] {border-radius: 10px; border: 1px solid var(--line);}
    ::-webkit-scrollbar {width: 10px; height: 10px;}
    ::-webkit-scrollbar-thumb {background: var(--line); border-radius: 8px;}
</style>
""", unsafe_allow_html=True)

# ---------- Data ----------
DATA_FILE = Path("data/processed/audience_inventory.csv")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    numeric_columns = [
        "cpm_inr", "monthly_users", "floor_cpm_inr", "metro_share_pct", "metro_reach",
        "gender_male_pct", "gender_female_pct", "gender_unknown_pct",
        "age_18_24_pct", "age_25_34_pct", "age_35_44_pct", "age_45_54_pct", "age_55_plus_pct",
        "income_premium_pct", "income_upper_middle_pct", "income_middle_pct", "income_lower_middle_pct", "income_value_pct"
    ]
    for col in numeric_columns:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col].astype(str).str.replace(",", "", regex=False), errors="coerce")
    return data

try:
    df = load_data()
except Exception as exc:
    st.error(f"Could not load inventory data: {exc}")
    st.info("Check that data/processed/audience_inventory.csv exists in your project folder.")
    st.stop()

required_text_cols = ["property_name", "platform", "media_type", "environment", "geography", "content_category", "languages", "affinities"]
for col in required_text_cols:
    if col not in df.columns:
        df[col] = "Not specified"
for col in ["cpm_inr", "floor_cpm_inr", "monthly_users", "metro_share_pct"]:
    if col not in df.columns:
        df[col] = 0

# ---------- Header ----------
st.markdown("""
<div class="hero">
  <h1>SpendOptix Inventory Explorer</h1>
  <p>Discover, compare and shortlist Indian OTT, CTV, app and web advertising inventory.</p>
</div>
""", unsafe_allow_html=True)

header_left, header_right = st.columns([3, 1])
with header_left:
    st.caption("INVENTORY WORKSPACE  /  CAMPAIGN PLANNING")
with header_right:
    st.markdown(f"<div style='text-align:right;color:#8fa3bf;font-size:.85rem;padding-top:4px'><span style='color:#35d0ba'>●</span> {len(df)} properties loaded</div>", unsafe_allow_html=True)

# ---------- Sidebar filters ----------
st.sidebar.title("🔎 Explore inventory")
st.sidebar.caption("Choose filters to narrow the available supply.")
search_text = st.sidebar.text_input("Search inventory", placeholder="Property, category or language")

with st.sidebar.expander("Inventory attributes", expanded=True):
    platforms = st.multiselect("Platform", sorted(df["platform"].dropna().astype(str).unique()))
    media_types = st.multiselect("Media type", sorted(df["media_type"].dropna().astype(str).unique()))
    environments = st.multiselect("Environment", sorted(df["environment"].dropna().astype(str).unique()))
    geographies = st.multiselect("Geography", sorted(df["geography"].dropna().astype(str).unique()))
    categories = st.multiselect("Content category", sorted(df["content_category"].dropna().astype(str).unique()))
    language_options = sorted({x.strip() for values in df["languages"].dropna() for x in str(values).split(",") if x.strip()})
    languages = st.multiselect("Language", language_options)

with st.sidebar.expander("Audience attributes", expanded=False):
    selected_gender = st.multiselect("Gender", ["Male", "Female", "Unknown"])
    selected_age = st.multiselect("Age group", ["18-24", "25-34", "35-44", "45-54", "55+"])
    selected_income = st.multiselect("Household income", ["Premium", "Upper-Middle", "Middle", "Lower-Middle", "Value"])
    affinity_options = sorted({x.strip() for values in df["affinities"].dropna() for x in str(values).split(",") if x.strip()})
    selected_affinities = st.multiselect("Audience interests", affinity_options)
    minimum_gender_share = st.slider("Minimum gender share", 0, 100, 30, 5)
    minimum_age_share = st.slider("Minimum age share", 0, 100, 20, 5)
    minimum_income_share = st.slider("Minimum income share", 0, 100, 20, 5)
    minimum_metro_share = st.slider("Minimum estimated metro share", 0, 100, 30, 5)

with st.sidebar.expander("Pricing & campaign", expanded=True):
    cpm_min = float(df["floor_cpm_inr"].min()) if df["floor_cpm_inr"].notna().any() else 0.0
    cpm_max = float(df["floor_cpm_inr"].max()) if df["floor_cpm_inr"].notna().any() else 100.0
    if cpm_min == cpm_max:
        cpm_max = cpm_min + 1
    cpm_range = st.slider("Floor CPM range (₹)", min_value=cpm_min, max_value=cpm_max, value=(cpm_min, cpm_max))
    budget = st.number_input("Campaign budget (₹)", min_value=1000, value=100000, step=5000)

if st.sidebar.button("Clear all filters", use_container_width=True):
    st.session_state.clear()
    st.rerun()

# ---------- Filter logic ----------
filtered = df.copy()
if platforms: filtered = filtered[filtered["platform"].isin(platforms)]
if media_types: filtered = filtered[filtered["media_type"].isin(media_types)]
if environments: filtered = filtered[filtered["environment"].isin(environments)]
if geographies: filtered = filtered[filtered["geography"].isin(geographies)]
if categories: filtered = filtered[filtered["content_category"].isin(categories)]
if languages:
    filtered = filtered[filtered["languages"].apply(lambda v: any(x in [s.strip() for s in str(v).split(",")] for x in languages))]
if search_text.strip():
    mask = pd.Series(False, index=filtered.index)
    for col in ["property_name", "content_category", "languages"]:
        mask |= filtered[col].astype(str).str.contains(search_text.strip(), case=False, na=False)
    filtered = filtered[mask]

audience = filtered.copy()
gender_map = {"Male":"gender_male_pct", "Female":"gender_female_pct", "Unknown":"gender_unknown_pct"}
age_map = {"18-24":"age_18_24_pct", "25-34":"age_25_34_pct", "35-44":"age_35_44_pct", "45-54":"age_45_54_pct", "55+":"age_55_plus_pct"}
income_map = {"Premium":"income_premium_pct", "Upper-Middle":"income_upper_middle_pct", "Middle":"income_middle_pct", "Lower-Middle":"income_lower_middle_pct", "Value":"income_value_pct"}

def apply_share_filter(frame, selected, mapping, threshold):
    cols = [mapping[x] for x in selected if mapping.get(x) in frame.columns]
    if cols:
        return frame[frame[cols].ge(threshold).any(axis=1)]
    return frame

audience = apply_share_filter(audience, selected_gender, gender_map, minimum_gender_share)
audience = apply_share_filter(audience, selected_age, age_map, minimum_age_share)
audience = apply_share_filter(audience, selected_income, income_map, minimum_income_share)
if selected_affinities:
    audience = audience[audience["affinities"].apply(lambda v: any(x in [s.strip() for s in str(v).split(",")] for x in selected_affinities))]
if "metro_share_pct" in audience.columns:
    audience = audience[audience["metro_share_pct"].fillna(0) >= minimum_metro_share]
final_df = audience[
    audience["floor_cpm_inr"].between(cpm_range[0], cpm_range[1], inclusive="both")
].copy()
final_df["estimated_impressions"] = (budget / final_df["floor_cpm_inr"].replace(0, pd.NA) * 1000).round(0)

# ---------- Campaign brief ----------
with st.expander("📝 Campaign brief", expanded=False):
    brief = st.text_area("Describe your campaign", placeholder="Example: Reach women aged 25–34 in Hindi and English video inventory under ₹250 CPM.", height=85, key="brief_text")
    if st.button("Save campaign brief"):
        if brief.strip():
            st.session_state["saved_brief"] = brief.strip()
            st.success("Brief saved in this session. Adjust the filters in the sidebar to reflect the brief.")
        else:
            st.warning("Enter a campaign brief first.")
    if st.session_state.get("saved_brief"):
        st.info(st.session_state["saved_brief"])

# ---------- KPI strip ----------
st.markdown("### Campaign snapshot")
st.markdown("<div class='section-note'>Live summary based on your current filter selections.</div>", unsafe_allow_html=True)
metric_cols = st.columns(4)
metric_cols[0].metric("Matching properties", f"{len(final_df):,}")
metric_cols[1].metric("Average floor CPM", f"₹{final_df['floor_cpm_inr'].mean():,.2f}" if not final_df.empty else "—")
metric_cols[2].metric("Combined monthly reach", f"{final_df['monthly_users'].sum():,.0f}" if not final_df.empty else "—")
metric_cols[3].metric("Estimated impressions", f"{final_df['estimated_impressions'].sum():,.0f}" if not final_df.empty else "—")
st.caption("Audience, metro and impression figures are estimates based on the project's documented heuristics; they are not measured delivery forecasts.")

# ---------- Main tabs ----------
tab_inventory, tab_audience, tab_planner, tab_quality = st.tabs(["📦 Inventory", "👥 Audience insights", "📌 Planner & shortlist", "🛡️ Data quality"])

with tab_inventory:
    top_left, top_right = st.columns([3, 1])
    with top_left:
        st.subheader("Matching inventory")
        st.caption(f"Showing {len(final_df)} of {len(df)} available properties")
    with top_right:
        sort_label = st.selectbox("Sort results by", ["Floor CPM: low to high", "Floor CPM: high to low", "Monthly reach: high to low", "Original CPM: low to high"], label_visibility="collapsed")
    sort_lookup = {
        "Floor CPM: low to high": ("floor_cpm_inr", True),
        "Floor CPM: high to low": ("floor_cpm_inr", False),
        "Monthly reach: high to low": ("monthly_users", False),
        "Original CPM: low to high": ("cpm_inr", True),
    }
    sort_col, ascending = sort_lookup[sort_label]
    shown_df = final_df.sort_values(sort_col, ascending=ascending)
    display_cols = [c for c in ["property_name", "type", "platform", "media_type", "environment", "content_category", "languages", "floor_cpm_inr", "cpm_inr", "monthly_users", "estimated_impressions"] if c in shown_df.columns]
    if shown_df.empty:
        st.warning("No properties match the current filters. Try clearing one or more filters in the sidebar.")
    else:
        st.dataframe(shown_df[display_cols], use_container_width=True, hide_index=True, height=430,
                     column_config={
                         "floor_cpm_inr": st.column_config.NumberColumn("Floor CPM", format="₹%.2f"),
                         "cpm_inr": st.column_config.NumberColumn("Original CPM", format="₹%.2f"),
                         "monthly_users": st.column_config.NumberColumn("Monthly reach", format="localized"),
                         "estimated_impressions": st.column_config.NumberColumn("Est. impressions", format="localized"),
                     })
        csv_bytes = shown_df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Export matching inventory", csv_bytes, "SpendOptix_Filtered_Inventory.csv", "text/csv")

with tab_audience:
    st.subheader("Audience profile")
    st.caption("Explore estimated audience composition for the properties that match your filters.")
    if final_df.empty:
        st.info("No matching properties to analyse yet.")
    else:
        selected_property = st.selectbox("Choose a property", sorted(final_df["property_name"].dropna().unique()), key="audience_property")
        detail = final_df[final_df["property_name"] == selected_property].iloc[0]
        left, right = st.columns(2)
        with left:
            st.markdown("**Inventory overview**")
            for col, label in [("platform","Platform"),("media_type","Media type"),("environment","Environment"),("geography","Geography"),("content_category","Category"),("languages","Languages")]:
                if col in detail.index: st.write(f"**{label}:** {detail[col]}")
            st.markdown("**Pricing & reach**")
            st.write(f"**Floor CPM:** ₹{detail.get('floor_cpm_inr', 0):,.2f}")
            st.write(f"**Original CPM:** ₹{detail.get('cpm_inr', 0):,.2f}")
            st.write(f"**Monthly reach:** {detail.get('monthly_users', 0):,.0f}")
        with right:
            st.markdown("**Audience composition (%)**")
            audience_fields = {
                "Gender": ["gender_male_pct", "gender_female_pct", "gender_unknown_pct"],
                "Age": ["age_18_24_pct", "age_25_34_pct", "age_35_44_pct", "age_45_54_pct", "age_55_plus_pct"],
                "Household income": ["income_premium_pct", "income_upper_middle_pct", "income_middle_pct", "income_lower_middle_pct", "income_value_pct"]
            }
            for group, fields in audience_fields.items():
                available = {f.replace("_pct", "").replace("_", " ").title(): detail[f] for f in fields if f in detail.index and pd.notna(detail[f])}
                if available:
                    with st.expander(group, expanded=(group == "Gender")):
                        st.bar_chart(pd.Series(available), color="#35d0ba")
            st.write(f"**Estimated metro share:** {detail.get('metro_share_pct', 0):.0f}%")
            st.write(f"**Metro reach estimate:** {detail.get('metro_reach', 0):,.0f}")
            st.write(f"**Interests:** {detail.get('affinities', 'Not specified')}")
        with st.expander("Estimation transparency"):
            for col in ["derived_status", "estimation_method", "confidence", "audience_estimation_method"]:
                if col in detail.index: st.write(f"**{col.replace('_', ' ').title()}:** {detail[col]}")

with tab_planner:
    st.subheader("Campaign planner")
    st.caption("Use the budget input in the sidebar to estimate impressions at each property's floor CPM.")
    if final_df.empty:
        st.info("Apply filters to create a campaign shortlist.")
    else:
        planner_cols = st.columns(3)
        planner_cols[0].metric("Campaign budget", f"₹{budget:,.0f}")
        planner_cols[1].metric("Properties available", len(final_df))
        planner_cols[2].metric("Potential impressions*", f"{final_df['estimated_impressions'].sum():,.0f}")
        st.caption("*Simple estimate: budget ÷ floor CPM × 1,000, summed across matching properties. It does not allocate budget between properties.")
        shortlist_names = st.multiselect("Add properties to your shortlist", sorted(final_df["property_name"].dropna().unique()), key="shortlist_names")
        if shortlist_names:
            shortlist_df = final_df[final_df["property_name"].isin(shortlist_names)].copy()
            st.markdown(f"**{len(shortlist_df)} properties in your shortlist**")
            st.dataframe(shortlist_df[display_cols if 'display_cols' in locals() else shortlist_df.columns.tolist()], use_container_width=True, hide_index=True)
            st.download_button("⬇️ Download shortlist", shortlist_df.to_csv(index=False).encode("utf-8"), "SpendOptix_Campaign_Shortlist.csv", "text/csv")
        else:
            st.info("Choose one or more properties above to build your shortlist.")

with tab_quality:
    st.subheader("Data validation")
    st.caption("Automated checks on the loaded inventory dataset.")
    checks = []
    missing_count = int(df.isna().sum().sum())
    checks.append(("Missing data cells", missing_count == 0, missing_count))
    if {"floor_cpm_inr", "cpm_inr"}.issubset(df.columns):
        bad = int((df["floor_cpm_inr"] > df["cpm_inr"]).sum())
        checks.append(("Floor CPM does not exceed original CPM", bad == 0, bad))
    for label, cols in [
        ("Gender percentages total 100%", ["gender_male_pct", "gender_female_pct", "gender_unknown_pct"]),
        ("Age percentages total 100%", ["age_18_24_pct", "age_25_34_pct", "age_35_44_pct", "age_45_54_pct", "age_55_plus_pct"]),
        ("Income percentages total 100%", ["income_premium_pct", "income_upper_middle_pct", "income_middle_pct", "income_lower_middle_pct", "income_value_pct"]),
    ]:
        if all(c in df.columns for c in cols):
            bad = int(((df[cols].sum(axis=1) - 100).abs() > 0.1).sum())
            checks.append((label, bad == 0, bad))
    if "cpm_inr" in df.columns:
        bad = int((df["cpm_inr"].isna() | (df["cpm_inr"] <= 0)).sum())
        checks.append(("Original CPM is valid and positive", bad == 0, bad))
    if "monthly_users" in df.columns:
        bad = int((df["monthly_users"].isna() | (df["monthly_users"] <= 0)).sum())
        checks.append(("Monthly reach is positive", bad == 0, bad))
    if "languages" in df.columns:
        bad = int((df["languages"].isna() | (df["languages"].astype(str).str.strip() == "")).sum())
        checks.append(("Language information is available", bad == 0, bad))
    for label, passed, issue_count in checks:
        (st.success if passed else st.warning)(f"{'PASS' if passed else 'REVIEW'} · {label}" + ("" if passed else f" — {issue_count} affected records"))
    st.info("Important: demographic and metro audience fields are heuristic estimates, not measured user-level data or verified publisher guarantees.")

# Footer
st.divider()
st.caption("SpendOptix Inventory Explorer · Built for campaign discovery and planning · Audience estimates should be validated with inventory partners before activation.")