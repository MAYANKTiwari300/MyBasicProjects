from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Gurgaon Property Intelligence",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DATA_DIR = Path(__file__).resolve().parent
REQUIRED_COLUMNS = {
    "price",
    "area",
    "rate_per_sqft",
    "status",
    "locality",
    "company_name",
    "flat_type",
    "rera_approval",
    "bhk_count",
}
COLORS = {
    "navy": "#172554",
    "blue": "#4263eb",
    "teal": "#14b8a6",
    "amber": "#f59e0b",
    "red": "#ef6b6b",
}
CHART_CONFIG = {"displayModeBar": False}


@st.cache_data(show_spinner=False)
def load_listings():
    data_path = DATA_DIR / "cleaned_data.csv"
    if not data_path.exists():
        data_path = DATA_DIR / "data.csv"
    if not data_path.exists():
        raise FileNotFoundError(
            "Could not find cleaned_data.csv or data.csv beside app.py."
        )

    listings = pd.read_csv(data_path)
    listings.columns = (
        listings.columns.str.strip().str.lower().str.replace(" ", "_")
    )
    missing_columns = REQUIRED_COLUMNS.difference(listings.columns)
    if missing_columns:
        raise ValueError(
            f"{data_path.name} is missing required columns: "
            f"{', '.join(sorted(missing_columns))}"
        )

    for column in ("price", "area", "rate_per_sqft", "bhk_count"):
        listings[column] = pd.to_numeric(
            listings[column].astype(str).str.replace(",", "", regex=False),
            errors="coerce",
        )

    listings["status"] = listings["status"].astype(str).str.strip().str.title()
    listings["flat_type"] = (
        listings["flat_type"].astype(str).str.strip().str.title()
    )
    listings["locality"] = listings["locality"].astype(str).str.strip()
    listings["company_name"] = (
        listings["company_name"].astype(str).str.strip()
    )
    rera_values = listings["rera_approval"].astype(str).str.strip().str.lower()
    listings["rera_approval"] = rera_values.map(
        {
            "approved by rera": "Approved",
            "true": "Approved",
            "not approved by rera": "Not approved",
            "false": "Not approved",
        }
    )
    listings = listings.dropna(
        subset=[
            "price",
            "area",
            "rate_per_sqft",
            "bhk_count",
            "status",
            "locality",
            "company_name",
            "flat_type",
        ]
    )
    listings = listings[
        (listings["price"] > 0) & (listings["area"] > 0)
    ].copy()
    listings["bhk_label"] = listings["bhk_count"].apply(
        lambda value: f"{int(value)} BHK"
        if 1 <= value <= 8 and value == int(value)
        else "Other / N/A"
    )
    return listings


def format_crore(value):
    return f"₹{value / 10_000_000:,.2f} Cr"


def format_rupees(value):
    return f"₹{value:,.0f}"


def make_chart_layout(fig, height=350):
    fig.update_layout(
        height=height,
        margin=dict(l=12, r=12, t=48, b=42),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#475569", size=12),
        title=dict(x=0.02, xanchor="left"),
        legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="left", x=0),
    )
    fig.update_xaxes(showgrid=True, gridcolor="#edf1f7", zeroline=False)
    fig.update_yaxes(showgrid=False, zeroline=False)
    return fig


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    .stApp { background: #f5f7fb; color: #172554; }
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    h1, h2, h3 { font-family: 'Manrope', sans-serif !important; color: #172554; }
    .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1500px; }
    section[data-testid="stSidebar"] { background: #14213d; }
    section[data-testid="stSidebar"] * { color: #eef2ff; }
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background: #1e2d4d; border-color: #344567;
    }
    section[data-testid="stSidebar"] div[data-baseweb="tag"] {
        background: #4263eb; color: #fff;
    }
    .hero {
        padding: 1.65rem 1.9rem; border-radius: 18px; margin-bottom: 1.35rem;
        color: #f8fafc; background: linear-gradient(115deg, #172554 0%, #233d73 62%, #3157a4 100%);
        box-shadow: 0 12px 30px rgba(23, 37, 84, .12);
    }
    .hero-kicker { color: #a9c5ff; font-weight: 700; font-size: .73rem; letter-spacing: .14em; }
    .hero-title { color: #fff; font: 800 2rem 'Manrope', sans-serif; margin: .25rem 0 .3rem; }
    .hero-copy { color: #d7e2f5; font-size: .97rem; margin: 0; }
    .section-label {
        color: #64748b; font-size: .72rem; font-weight: 700;
        letter-spacing: .11em; text-transform: uppercase; margin: .6rem 0 .2rem;
    }
    div[data-testid="stMetric"] {
        background: #fff; border: 1px solid #e8edf5; border-radius: 14px;
        padding: 1rem 1.1rem; box-shadow: 0 3px 12px rgba(15, 23, 42, .035);
    }
    div[data-testid="stMetricLabel"] { color: #64748b; font-weight: 600; }
    div[data-testid="stMetricValue"] { color: #172554; font-family: 'Manrope', sans-serif; }
    div[data-testid="stPlotlyChart"] {
        background: #fff; border: 1px solid #e8edf5; border-radius: 14px;
        padding: .5rem .55rem .15rem; box-shadow: 0 3px 12px rgba(15, 23, 42, .035);
    }
    .stCaption { color: #64748b; }
    @media (max-width: 900px) {
        .block-container { padding: 1.5rem 1rem 2rem; }
        .hero { padding: 1.35rem; }
        .hero-title { font-size: 1.65rem; line-height: 1.2; }
        div[data-testid="stHorizontalBlock"] { flex-wrap: wrap; gap: .8rem; }
        div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
            flex: 1 1 calc(50% - .8rem) !important;
            min-width: calc(50% - .8rem) !important;
            width: calc(50% - .8rem) !important;
        }
    }
    @media (max-width: 620px) {
        div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
            flex-basis: 100% !important;
            min-width: 100% !important;
            width: 100% !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

try:
    df = load_listings()
except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
    st.error(f"Unable to load the property dataset: {error}")
    st.stop()

with st.sidebar:
    st.markdown("## 🏙️ Property IQ")
    st.caption("GURGAON · MARKET EXPLORER")
    st.divider()
    st.markdown("### Refine listings")

    status_options = sorted(df["status"].dropna().unique().tolist())
    selected_status = st.multiselect(
        "Listing status", status_options, default=status_options
    )
    property_options = sorted(df["flat_type"].dropna().unique().tolist())
    selected_types = st.multiselect(
        "Property type", property_options, default=property_options
    )
    locality_options = ["All localities"] + sorted(
        df["locality"].dropna().unique().tolist()
    )
    selected_locality = st.selectbox("Locality", locality_options)
    builder_options = ["All developers"] + sorted(
        df["company_name"].dropna().unique().tolist()
    )
    selected_builder = st.selectbox("Developer", builder_options)
    rera_filter = st.selectbox(
        "RERA approval", ["All", "Approved", "Not approved"]
    )

    bhk_options = ["All configurations"] + sorted(
        df["bhk_label"].unique(),
        key=lambda label: (label == "Other / N/A", label),
    )
    selected_bhk = st.selectbox(
        "Configuration",
        bhk_options,
        help="Unusual or missing BHK values are grouped as Other / N/A.",
    )
    st.divider()
    st.caption("Source: project listing dataset · Gurgaon, India")

filtered = df[
    df["status"].isin(selected_status)
    & df["flat_type"].isin(selected_types)
].copy()
if selected_locality != "All localities":
    filtered = filtered[filtered["locality"] == selected_locality]
if selected_builder != "All developers":
    filtered = filtered[filtered["company_name"] == selected_builder]
if rera_filter != "All":
    filtered = filtered[filtered["rera_approval"] == rera_filter]
if selected_bhk != "All configurations":
    filtered = filtered[filtered["bhk_label"] == selected_bhk]

st.markdown(
    """
    <div class="hero">
      <div class="hero-kicker">GURGAON RESIDENTIAL MARKET · ANALYTICS</div>
      <div class="hero-title">Property Intelligence</div>
      <p class="hero-copy">A clearer view of pricing, demand, and the neighborhoods shaping the market.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="section-label">Market snapshot</div>', unsafe_allow_html=True)
if filtered.empty:
    st.warning("No listings match these filters. Try broadening your selection.")
    st.stop()

median_price = filtered["price"].median()
median_rate = filtered["rate_per_sqft"].median()
median_area = filtered["area"].median()
locality_counts = filtered["locality"].value_counts()
top_locality = locality_counts.index[0]
top_locality_count = int(locality_counts.iloc[0])

metric_columns = st.columns(4)
metric_columns[0].metric("Listings analyzed", f"{len(filtered):,}")
metric_columns[1].metric("Median asking price", format_crore(median_price))
metric_columns[2].metric("Median rate / sq ft", format_rupees(median_rate))
metric_columns[3].metric("Median home area", f"{median_area:,.0f} sq ft")
st.caption(
    f"Showing {len(filtered):,} of {len(df):,} listings · "
    f"Most represented locality: {top_locality} ({top_locality_count:,} listings)"
)

st.markdown('<div class="section-label">Pricing & market mix</div>', unsafe_allow_html=True)
left, right = st.columns([1.45, 1])

with left:
    locality_prices = (
        filtered.groupby("locality", as_index=False)
        .agg(
            median_price=("price", "median"),
            listings=("price", "size"),
        )
    )
    minimum_locality_count = min(5, max(1, int(len(filtered) * 0.01)))
    reliable_localities = locality_prices[
        locality_prices["listings"] >= minimum_locality_count
    ]
    if reliable_localities.empty:
        reliable_localities = locality_prices
    locality_chart = px.bar(
        reliable_localities.nlargest(10, "median_price").sort_values("median_price"),
        x="median_price",
        y="locality",
        orientation="h",
        color="median_price",
        color_continuous_scale=["#b9d1ff", COLORS["blue"]],
        custom_data=["listings"],
        labels={"median_price": "Median asking price", "locality": ""},
        title="Which localities command the highest prices?",
    )
    locality_chart.update_traces(
        hovertemplate="%{y}<br>Median price: ₹%{x:,.0f}<br>Listings: %{customdata[0]:,}<extra></extra>"
    )
    locality_chart.update_coloraxes(showscale=False)
    locality_chart = make_chart_layout(locality_chart, 390)
    st.plotly_chart(locality_chart, width="stretch", config=CHART_CONFIG)
    st.caption(
        "Localities need at least "
        f"{minimum_locality_count} listing(s) to reduce thin-sample noise."
    )

with right:
    status_mix = (
        filtered["status"].value_counts().rename_axis("status").reset_index(name="listings")
    )
    status_chart = px.pie(
        status_mix,
        names="status",
        values="listings",
        hole=0.68,
        color="status",
        color_discrete_sequence=[COLORS["blue"], COLORS["teal"], COLORS["amber"], "#94a3b8"],
        title="What is the listing status mix?",
    )
    status_chart.update_traces(
        textposition="inside",
        textinfo="percent",
        hovertemplate="%{label}<br>%{value:,} listings (%{percent})<extra></extra>",
    )
    status_chart = make_chart_layout(status_chart, 390)
    st.plotly_chart(status_chart, width="stretch", config=CHART_CONFIG)

st.markdown('<div class="section-label">Property value drivers</div>', unsafe_allow_html=True)
left, right = st.columns([1.3, 1])

with left:
    scatter_data = filtered.loc[
        (filtered["area"] > 0) & (filtered["price"] > 0)
    ]
    if len(scatter_data) > 1800:
        scatter_data = scatter_data.sample(1800, random_state=17)
    scatter_chart = px.scatter(
        scatter_data,
        x="area",
        y="price",
        color="flat_type",
        opacity=0.58,
        log_x=True,
        log_y=True,
        custom_data=["locality", "status", "company_name"],
        labels={
            "area": "Area (sq ft · log scale)",
            "price": "Asking price (₹ · log scale)",
            "flat_type": "Property type",
        },
        title="How does property size relate to asking price?",
        color_discrete_sequence=px.colors.qualitative.Safe,
    )
    scatter_chart.update_traces(
        hovertemplate=(
            "%{customdata[0]} · %{customdata[2]}<br>"
            "%{x:,.0f} sq ft · ₹%{y:,.0f}<br>%{customdata[1]}<extra></extra>"
        )
    )
    scatter_chart = make_chart_layout(scatter_chart, 390)
    st.plotly_chart(scatter_chart, width="stretch", config=CHART_CONFIG)
    st.caption("Log scales keep the wide range of home sizes and prices readable.")

with right:
    bhk_data = filtered[filtered["bhk_count"].between(1, 8)].copy()
    if bhk_data.empty:
        st.info("No standard BHK configurations match the selected filters.")
    else:
        bhk_summary = (
            bhk_data.groupby("bhk_label", as_index=False)
            .agg(
                median_rate=("rate_per_sqft", "median"),
                listings=("rate_per_sqft", "size"),
            )
            .sort_values("bhk_label")
        )
        bhk_chart = px.bar(
            bhk_summary,
            x="bhk_label",
            y="median_rate",
            color="median_rate",
            color_continuous_scale=["#b8eee6", COLORS["teal"]],
            custom_data=["listings"],
            labels={"bhk_label": "Configuration", "median_rate": "Median ₹ / sq ft"},
            title="Does configuration affect the rate per sq ft?",
        )
        bhk_chart.update_traces(
            hovertemplate="%{x}<br>Median rate: ₹%{y:,.0f}<br>Listings: %{customdata[0]:,}<extra></extra>"
        )
        bhk_chart.update_coloraxes(showscale=False)
        bhk_chart = make_chart_layout(bhk_chart, 390)
        st.plotly_chart(bhk_chart, width="stretch", config=CHART_CONFIG)

st.markdown('<div class="section-label">Trust & competition</div>', unsafe_allow_html=True)
left, right = st.columns([1, 1.3])

with left:
    rera_data = (
        filtered.groupby("rera_approval", dropna=False, as_index=False)
        .agg(median_price=("price", "median"), listings=("price", "size"))
    )
    if rera_data.empty:
        st.info("RERA status is not available for these listings.")
    else:
        rera_chart = px.bar(
            rera_data,
            x="rera_approval",
            y="median_price",
            color="rera_approval",
            custom_data=["listings"],
            color_discrete_map={
                "Approved": COLORS["teal"],
                "Not approved": COLORS["amber"],
            },
            labels={
                "rera_approval": "RERA status",
                "median_price": "Median asking price",
            },
            title="How does median price compare by RERA status?",
        )
        rera_chart.update_traces(
            hovertemplate="%{x}<br>Median price: ₹%{y:,.0f}<br>Listings: %{customdata[0]:,}<extra></extra>"
        )
        rera_chart = make_chart_layout(rera_chart, 340)
        st.plotly_chart(rera_chart, width="stretch", config=CHART_CONFIG)

with right:
    builder_summary = (
        filtered.groupby("company_name", as_index=False)
        .agg(
            listings=("price", "size"),
            median_price=("price", "median"),
            median_rate=("rate_per_sqft", "median"),
        )
        .nlargest(10, "listings")
        .sort_values("listings")
        .rename(
            columns={
                "company_name": "Developer",
                "listings": "Listings",
                "median_price": "Median price",
                "median_rate": "Median ₹ / sq ft",
            }
        )
    )
    builder_chart = px.bar(
        builder_summary,
        x="Listings",
        y="Developer",
        orientation="h",
        color="Listings",
        color_continuous_scale=["#c9d8fa", COLORS["navy"]],
        custom_data=["Median price", "Median ₹ / sq ft"],
        title="Which developers have the most listings?",
    )
    builder_chart.update_traces(
        hovertemplate=(
            "%{y}<br>Listings: %{x:,}<br>Median price: ₹%{customdata[0]:,.0f}"
            "<br>Median rate: ₹%{customdata[1]:,.0f} / sq ft<extra></extra>"
        )
    )
    builder_chart.update_coloraxes(showscale=False)
    builder_chart = make_chart_layout(builder_chart, 340)
    st.plotly_chart(builder_chart, width="stretch", config=CHART_CONFIG)

with st.expander("Explore the filtered listings"):
    display_columns = [
        "property_type",
        "locality",
        "company_name",
        "status",
        "price",
        "area",
        "rate_per_sqft",
        "rera_approval",
    ]
    table_data = filtered[display_columns].rename(
        columns={
            "property_type": "Property",
            "locality": "Locality",
            "company_name": "Developer",
            "status": "Status",
            "price": "Price (₹)",
            "area": "Area (sq ft)",
            "rate_per_sqft": "Rate (₹ / sq ft)",
            "rera_approval": "RERA",
        }
    )
    st.dataframe(table_data, width="stretch", hide_index=True)
    st.download_button(
        "Download filtered listings as CSV",
        data=table_data.to_csv(index=False).encode("utf-8"),
        file_name="gurgaon_property_listings.csv",
        mime="text/csv",
    )

st.caption(
    "Analysis uses asking-price listings from the supplied project dataset; "
    "figures are descriptive and are not live transaction or investment advice."
)
