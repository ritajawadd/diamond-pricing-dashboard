from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = Path(__file__).parent / "data" / "diamonds.csv"
CUTS = ["Fair", "Good", "Very Good", "Premium", "Ideal"]
CLARITIES = ["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"]
COLORS = ["#087D73", "#3259A5", "#A85C1A", "#8653AA", "#526678"]


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


def price_delta(current, baseline):
    return f"{(current / baseline - 1):+.1%} vs full dataset"


st.set_page_config(page_title="Diamond Pricing Dashboard", layout="wide")
st.title("Diamond Pricing Dashboard")
st.caption("Compare listed prices by weight and quality. All prices are in USD.")

data = load_data()
with st.sidebar:
    st.header("Filters")
    cuts = st.multiselect("Cut quality", CUTS, default=CUTS)
    colors = sorted(data["color"].unique())
    selected_colors = st.multiselect("Color grade", colors, default=colors)
    clarities = st.multiselect("Clarity grade", CLARITIES, default=CLARITIES)
    minimum = float(data["carat"].min())
    maximum = float(data["carat"].max())
    low, high = st.slider("Carat weight", minimum, maximum, (minimum, maximum), step=0.01)

selected = data.loc[
    data["cut"].isin(cuts)
    & data["color"].isin(selected_colors)
    & data["clarity"].isin(clarities)
    & data["carat"].between(low - 1e-9, high + 1e-9)
].copy()

if selected.empty:
    st.warning("No diamonds match these filters. Select more grades or widen the carat range.")
    st.stop()

selected["price_per_carat"] = selected["price"] / selected["carat"]
median_price = selected["price"].median()
median_carat = selected["carat"].median()
median_unit_price = selected["price_per_carat"].median()
cards = st.columns(4)
cards[0].metric("Diamonds", f"{len(selected):,}", f"{len(selected) / len(data):.1%} of dataset", delta_color="off")
cards[1].metric("Median price", f"${median_price:,.0f}", price_delta(median_price, data["price"].median()), delta_color="off")
cards[2].metric("Median weight", f"{median_carat:.2f} ct", price_delta(median_carat, data["carat"].median()), delta_color="off")
cards[3].metric("Median price per carat", f"${median_unit_price:,.0f}",
                price_delta(median_unit_price, (data["price"] / data["carat"]).median()), delta_color="off")

cut_summary = selected.groupby("cut", as_index=False).agg(
    median_price=("price", "median"), diamonds=("price", "size"), median_carat=("carat", "median")
)
most_common = cut_summary.sort_values(["diamonds", "cut"], ascending=[False, True]).iloc[0]
st.info(
    f"{most_common['cut']} is the most common cut in this selection "
    f"({most_common['diamonds'] / len(selected):.1%} of records), with a median price "
    f"of ${most_common['median_price']:,.0f} and median weight of {most_common['median_carat']:.2f} ct. "
    "Narrow the carat range before comparing price across grades."
)

weights = selected.assign(
    band_start=((selected["carat"] * 100).round().astype(int) // 25) * 0.25
)
weight_summary = weights.groupby("band_start", as_index=False).agg(
    median_price=("price", "median"), diamonds=("price", "size")
)
weight_summary["band"] = weight_summary["band_start"].map(lambda c: f"{c:.2f} to <{c + 0.25:.2f}")
trend = px.line(weight_summary, x="band", y="median_price", markers=True,
                title="Median price by carat band", hover_data=["diamonds"],
                labels={"band": "Carat band", "median_price": "Median price (USD)", "diamonds": "Diamonds"},
                color_discrete_sequence=COLORS)
trend.update_xaxes(type="category")

comparison = px.bar(cut_summary, x="cut", y="median_price",
                    title="Median price by cut", hover_data=["diamonds", "median_carat"],
                    category_orders={"cut": CUTS}, color_discrete_sequence=COLORS,
                    labels={"cut": "Cut", "median_price": "Median price (USD)",
                            "diamonds": "Diamonds", "median_carat": "Median weight (ct)"})

sample = selected.sample(n=min(len(selected), 5000), random_state=42)
relationship = px.scatter(sample, x="carat", y="price", color="cut", opacity=0.55,
                          title=f"Price vs. carat weight ({len(sample):,} diamonds shown)",
                          hover_data=["color", "clarity"], category_orders={"cut": CUTS},
                          color_discrete_map=dict(zip(CUTS, COLORS)),
                          labels={"carat": "Weight (ct)", "price": "Price (USD)", "cut": "Cut"})

for chart in (trend, comparison, relationship):
    chart.update_layout(margin=dict(l=15, r=15, t=55, b=15))
    chart.update_yaxes(tickprefix="$", separatethousands=True)
    st.plotly_chart(chart, use_container_width=True)

st.download_button("Download filtered CSV", selected.to_csv(index=False).encode("utf-8"),
                   "filtered_diamond_prices.csv", "text/csv")
