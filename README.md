
# SpendOptix Inventory Explorer

An interactive inventory exploration and campaign planning tool for Indian OTT, CTV and Web advertising inventory.

## Features

- Explore advertising inventory across OTT, CTV and Web.
- Filter by platform, media type, environment, geography and content category.
- Target audiences by gender, age, household income and interests.
- Filter by estimated metro audience share.
- Compare floor CPM and monthly audience reach.
- Estimate impressions based on campaign budget.
- View individual property and audience details.
- Create and download campaign shortlists.
- Export filtered inventory as CSV.
- View inventory insights and data quality checks.

## Technology Stack

- Python
- Streamlit
- Pandas
- Plotly

## Project Structure

```text
SpendOptix-Inventory-Explorer/
├── app.py
├── data/
│   ├── inventory.csv
│   └── processed/
├── src/
│   ├── clean_inventory.py
│   ├── enrich_inventory.py
│   └── audience_intelligence.py
├── requirements.txt
└── README.md
```

## Run Locally

1. Clone the repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Run the data processing scripts:

   python src/clean_inventory.py
   python src/enrich_inventory.py
   python src/audience_intelligence.py

4. Start the application:

   streamlit run app.py

## Data Methodology

The original sample inventory provides property names, inventory types, CPM and monthly users.

Additional attributes, including platform, category, language, geography and audience demographics, are estimated using heuristic rules.

These estimates are not verified user-level audience measurements. They should be treated as directional planning inputs.

## Limitations

- Audience demographics are estimated, not measured.
- Geographic audience distributions require further validation.
- Inventory availability and deal eligibility are not verified in real time.
- Campaign impression estimates assume the selected CPM and do not guarantee delivery.

## AI Assistance

AI tools were used to assist with development, code generation, debugging and documentation. The implementation and outputs should be reviewed and validated before production use.
