import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from io import BytesIO
from datetime import datetime


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Cloud Infrastructure Analytics",
    page_icon="☁️",
    layout="wide"
)


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "cleaned_infrastructure.csv"

ANOMALY_FILE = (
    BASE_DIR / "outputs" / "anomalies" / "detected_anomalies.csv"
)

FORECAST_FILE = (
    BASE_DIR / "outputs" / "forecasts" / "cost_forecast.csv"
)

RECOMMENDATION_FILE = (
    BASE_DIR / "outputs" / "recommendations"
    / "optimization_recommendations.csv"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    .main {
        background-color: #f7f9fc;
    }

    .block-container {
        padding-top: 2rem;
    }

    h1 {
        color: #12345a;
    }

    h2, h3 {
        color: #234b70;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e1e8f0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.04);
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_csv(file_path):
    if file_path.exists():
        return pd.read_csv(file_path)
    return pd.DataFrame()


df = load_csv(DATA_FILE)
anomaly_df = load_csv(ANOMALY_FILE)
forecast_df = load_csv(FORECAST_FILE)
recommendation_df = load_csv(RECOMMENDATION_FILE)


# --------------------------------------------------
# CHECK MAIN DATA
# --------------------------------------------------

st.title("☁️ Cloud Infrastructure Data Analytics")

st.markdown(
    "Cloud Resource Monitoring | Cost Analytics | "
    "Anomaly Detection | Forecasting"
)

st.divider()

if df.empty:
    st.error(
        "Dataset not found or empty. "
        "Please run generate_data.py and preprocess.py first."
    )
    st.stop()


required_columns = [
    "timestamp",
    "resource_id",
    "service",
    "region",
    "cpu_percent",
    "memory_percent",
    "cost_inr"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(f"Missing dataset columns: {missing_columns}")
    st.stop()


# Convert timestamp to datetime

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    errors="coerce"
)

numeric_columns = [
    "cpu_percent",
    "memory_percent",
    "cost_inr",
    "storage_gb",
    "network_mb",
    "requests",
    "uptime_percent"
]

for column in numeric_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🔎 Dashboard Filters")

regions = sorted(
    df["region"].dropna().unique().tolist()
)

services = sorted(
    df["service"].dropna().unique().tolist()
)

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

selected_services = st.sidebar.multiselect(
    "Select Service",
    services,
    default=services
)

filtered_df = df[
    df["region"].isin(selected_regions)
    & df["service"].isin(selected_services)
].copy()


if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()


st.sidebar.divider()

st.sidebar.info(
    "Cloud Infrastructure Analytics Dashboard"
)


# --------------------------------------------------
# INFRASTRUCTURE OVERVIEW
# --------------------------------------------------

st.header("📊 Infrastructure Overview")

total_records = len(filtered_df)

average_cpu = filtered_df["cpu_percent"].mean()

average_memory = filtered_df["memory_percent"].mean()

total_cost = filtered_df["cost_inr"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Records",
    f"{total_records:,}"
)

col2.metric(
    "Average CPU",
    f"{average_cpu:.2f}%"
)

col3.metric(
    "Average Memory",
    f"{average_memory:.2f}%"
)

col4.metric(
    "Total Cost",
    f"₹{total_cost:,.2f}"
)


# --------------------------------------------------
# COST ANALYTICS
# --------------------------------------------------

st.divider()

st.header("💰 Cost Analytics")

cost_col1, cost_col2 = st.columns(2)


with cost_col1:

    st.subheader("Cost by Cloud Service")

    service_cost = (
        filtered_df.groupby("service")["cost_inr"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    service_cost.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Cloud Service")
    ax.set_ylabel("Cost (INR)")
    ax.set_title("Total Cost by Service")

    plt.xticks(rotation=30)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


with cost_col2:

    st.subheader("Cost by Region")

    region_cost = (
        filtered_df.groupby("region")["cost_inr"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    region_cost.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Region")
    ax.set_ylabel("Cost (INR)")
    ax.set_title("Total Cost by Region")

    plt.xticks(rotation=30)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


# --------------------------------------------------
# RESOURCE UTILIZATION
# --------------------------------------------------

st.divider()

st.header("⚙️ Resource Utilization")

util_col1, util_col2 = st.columns(2)


with util_col1:

    st.subheader("CPU Utilization")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.hist(
        filtered_df["cpu_percent"].dropna(),
        bins=20
    )

    ax.set_xlabel("CPU Usage (%)")
    ax.set_ylabel("Frequency")
    ax.set_title("CPU Utilization Distribution")

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


with util_col2:

    st.subheader("Memory Utilization")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.hist(
        filtered_df["memory_percent"].dropna(),
        bins=20
    )

    ax.set_xlabel("Memory Usage (%)")
    ax.set_ylabel("Frequency")
    ax.set_title("Memory Utilization Distribution")

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


# --------------------------------------------------
# ANOMALY DETECTION
# --------------------------------------------------

st.divider()

st.header("🚨 Anomaly Detection")

if not anomaly_df.empty:

    display_anomalies = anomaly_df.copy()

    if "region" in display_anomalies.columns:
        display_anomalies = display_anomalies[
            display_anomalies["region"].isin(selected_regions)
        ]

    if "service" in display_anomalies.columns:
        display_anomalies = display_anomalies[
            display_anomalies["service"].isin(selected_services)
        ]

    anomaly_col1, anomaly_col2 = st.columns(2)

    anomaly_col1.metric(
        "Detected Anomalies",
        f"{len(display_anomalies):,}"
    )

    anomaly_col2.metric(
        "Detection Method",
        "Isolation Forest"
    )

    st.caption(
        "These are statistical outliers detected in the "
        "synthetic infrastructure dataset."
    )

    st.subheader("Detected Anomaly Records")

    st.dataframe(
        display_anomalies,
        width="stretch"
    )

else:

    st.warning(
        "Anomaly results not found. "
        "Please run anomaly_detection.py."
    )


# --------------------------------------------------
# COST FORECASTING
# --------------------------------------------------

st.divider()

st.header("📈 Cloud Cost Forecasting")

if not forecast_df.empty:

    st.subheader("Predicted Cloud Cost")

    st.dataframe(
        forecast_df,
        width="stretch"
    )

    forecast_numeric = forecast_df.select_dtypes(
        include="number"
    )

    if not forecast_numeric.empty:

        forecast_columns = [
            column for column in forecast_numeric.columns
            if "cost" in column.lower()
            or "forecast" in column.lower()
            or "predict" in column.lower()
        ]

        if forecast_columns:

            selected_forecast_column = forecast_columns[0]

            fig, ax = plt.subplots(figsize=(10, 4))

            ax.plot(
                forecast_df[selected_forecast_column].values,
                marker="o"
            )

            ax.set_title("Cloud Cost Forecast")
            ax.set_xlabel("Forecast Period")
            ax.set_ylabel("Predicted Cost (INR)")

            plt.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        else:
            st.info(
                "Forecast data is available, but a cost "
                "forecast column could not be identified."
            )

else:

    st.warning(
        "Forecast file not found. "
        "Please run forecasting.py."
    )


# --------------------------------------------------
# OPTIMIZATION RECOMMENDATIONS
# --------------------------------------------------

st.divider()

st.header("💡 Optimization Recommendations")

if not recommendation_df.empty:

    st.dataframe(
        recommendation_df,
        width="stretch"
    )

else:

    st.warning(
        "Recommendations not found. "
        "Please run recommendations.py."
    )


# --------------------------------------------------
# RAW INFRASTRUCTURE DATA
# --------------------------------------------------

st.divider()

st.header("📋 Infrastructure Dataset")

st.write(
    "Explore the filtered cloud infrastructure records."
)

st.dataframe(
    filtered_df,
    width="stretch"
)


# --------------------------------------------------
# DOWNLOAD CSV REPORT
# --------------------------------------------------

st.divider()

st.header("📥 Download Reports")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download CSV Report",
    data=csv_data,
    file_name="cloud_infrastructure_report.csv",
    mime="text/csv",
    width="stretch"
)


# --------------------------------------------------
# PDF REPORT GENERATOR
# --------------------------------------------------

def generate_pdf(data):

    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle
    )
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import inch

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Cloud Infrastructure Data Analytics Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    summary_data = [
        ["Metric", "Value"],
        ["Total Records", str(len(data))],
        [
            "Average CPU",
            f"{data['cpu_percent'].mean():.2f}%"
        ],
        [
            "Average Memory",
            f"{data['memory_percent'].mean():.2f}%"
        ],
        [
            "Total Cost",
            f"INR {data['cost_inr'].sum():,.2f}"
        ]
    ]

    summary_table = Table(summary_data)

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#234b70")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    elements.append(summary_table)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Infrastructure Data (First 20 Records)",
            styles["Heading2"]
        )
    )

    pdf_data = data.head(20).copy()

    pdf_data = pdf_data.fillna("")

    pdf_data = pdf_data.astype(str)

    table_data = [
        pdf_data.columns.tolist()
    ]

    table_data.extend(
        pdf_data.values.tolist()
    )

    data_table = Table(
        table_data,
        repeatRows=1
    )

    data_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#234b70")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("PADDING", (0, 0), (-1, -1), 4)
        ])
    )

    elements.append(data_table)

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()


if st.button(
    "📄 Generate PDF Report",
    width="stretch"
):

    try:

        pdf_bytes = generate_pdf(filtered_df)

        st.download_button(
            label="⬇️ Download PDF Report",
            data=pdf_bytes,
            file_name="cloud_infrastructure_report.pdf",
            mime="application/pdf",
            width="stretch"
        )

        st.success("PDF report generated successfully!")

    except ModuleNotFoundError:

        st.error(
            "ReportLab library is missing. "
            "Run: python -m pip install reportlab"
        )

    except Exception as error:

        st.error(f"PDF generation failed: {error}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">
        Cloud Infrastructure Data Analytics |
        Academic Project |
        Built using Python, Pandas, Scikit-learn and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)