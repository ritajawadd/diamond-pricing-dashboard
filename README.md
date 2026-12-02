# Diamond Pricing Dashboard

Assignment 3 · Executive Business Intelligence

This Streamlit dashboard helps a retail pricing team compare listed prices for 53,940 round-cut diamonds. Filter by cut, color, clarity, or carat weight. Four KPI cards show the selected segment against the full dataset, three interactive Plotly charts show price patterns, and the download button exports the filtered rows with price per carat.

**Live demo** · [Open the Diamond Pricing Dashboard](https://diamond-pricing-dashboard-edpkafpe3ngnkvznnappcvb.streamlit.app/)

## Dashboard preview

![Diamond Pricing Dashboard running locally](docs/dashboard.png)

## Business recommendations

1. **Set price benchmarks by weight band.** The observed median rises from $1,960 at 0.50 to under 0.75 ct to $5,392 at 1.00 to under 1.25 ct. Compare new listings with their own weight band before repricing them.
2. **Review grades within comparable weight ranges.** Ideal has an overall median price of $1,810 and median weight of 0.54 ct. In the 1.00–1.09 ct segment, Ideal has a $5,532 median and Premium has a $5,075 median. Match color and clarity before proposing a cut premium.
3. **Set a minimum sample size for pricing decisions.** The 2.75 to under 3.00 ct band contains five observations. Check current supplier quotes or comparable listings before using sparse segments to set prices.

## Data and definitions

The [ggplot2 diamonds dataset](https://ggplot2.tidyverse.org/reference/diamonds.html) was obtained from the [seaborn-data CSV](https://github.com/mwaskom/seaborn-data/blob/master/diamonds.csv). Preparation retained carat, cut, color, clarity and price, then checked for missing values and nonpositive prices or weights. All 53,940 source records passed. Identical rows in the retained fields are preserved because the source provides no diamond IDs.

Prices are observed values in USD. The source has no dated sales or cost data, so the trend uses ordered quarter-carat bands. The scatter plots at most 5,000 reproducibly sampled records. KPIs, comparisons and downloads use every filtered record. Deltas compare filtered medians with full-dataset medians. The records describe prices, so their counts do not measure current demand or completed sales.

## Run locally

From this project folder, with Python 3.11 or newer:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed in the terminal.

## Publish

After cloning the included Git bundle, push the `main` branch to a GitHub repository. In [Streamlit Community Cloud](https://share.streamlit.io), create an app and choose that repository, branch `main`, and entrypoint `app.py`. After deployment, verify the resulting public URL on desktop and mobile and add it to this README. [Deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
