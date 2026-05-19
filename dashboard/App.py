import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Maritime Operations Dashboard",
    page_icon="🚢",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parents[1]
DATABASE_PATH = BASE_DIR / "database" / "maritime_operations.db"


@st.cache_data
def load_data():
    connection = sqlite3.connect(DATABASE_PATH)

    operational = pd.read_sql_query("""
        SELECT
            s.ship_id,
            s.Ship_name,
            s.operational_region,
            s.status,
            s.maintenance_risk,
            AVG(om.operational_efficiency_percent) AS avg_efficiency,
            AVG(om.fuel_consumption_tons) AS avg_fuel,
            AVG(om.delay_hours) AS avg_delay,
            AVG(om.co2_emissions_tons) AS avg_emissions
        FROM ships s
        JOIN operational_metrics om
            ON s.ship_id = om.ship_id
        GROUP BY
            s.ship_id,
            s.Ship_name,
            s.operational_region,
            s.status,
            s.maintenance_risk
    """, connection)

    maintenance = pd.read_sql_query("""
        SELECT
            s.ship_id,
            s.Ship_name,
            s.operational_region,
            s.maintenance_risk,
            COUNT(ml.maintenance_id) AS maintenance_records,
            SUM(ml.cost_usd) AS total_cost,
            AVG(ml.cost_usd) AS avg_cost,
            AVG(ml.downtime_days) AS avg_downtime
        FROM ships s
        JOIN maintenance_logs ml
            ON s.ship_id = ml.ship_id
        GROUP BY
            s.ship_id,
            s.Ship_name,
            s.operational_region,
            s.maintenance_risk
    """, connection)

    incidents = pd.read_sql_query("""
        SELECT
            severity,
            incident_type,
            incident_status,
            COUNT(*) AS total_incidents
        FROM incident_reports
        GROUP BY
            severity,
            incident_type,
            incident_status
    """, connection)

    crew = pd.read_sql_query("""
        SELECT
            role,
            contract_type,
            certification_level,
            COUNT(*) AS total_crew,
            AVG(years_experience) AS avg_experience,
            AVG(salary_usd) AS avg_salary
        FROM crew_members
        GROUP BY
            role,
            contract_type,
            certification_level
    """, connection)

    training = pd.read_sql_query("""
        SELECT
            training_type,
            training_status,
            COUNT(*) AS total_training,
            AVG(score) AS avg_score
        FROM training_records
        GROUP BY
            training_type,
            training_status
    """, connection)

    connection.close()

    return operational, maintenance, incidents, crew, training


operational, maintenance, incidents, crew, training = load_data()

# Clean text columns for filters
for df in [operational, maintenance]:
    df["operational_region"] = df["operational_region"].astype(str).str.strip()
    df["maintenance_risk"] = df["maintenance_risk"].astype(str).str.strip()

st.title("🚢 Maritime Operations & Crew Analytics Dashboard")
st.markdown(
    "Interactive business intelligence platform for fleet operations, maintenance, crew, incidents, and training analytics."
)

st.sidebar.header("Filters")

regions = ["All"] + sorted(operational["operational_region"].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Operational Region", regions)

risks = ["All"] + sorted(operational["maintenance_risk"].dropna().unique().tolist())
selected_risk = st.sidebar.selectbox("Maintenance Risk", risks)

filtered_operational = operational.copy()
filtered_maintenance = maintenance.copy()

if selected_region != "All":
    filtered_operational = filtered_operational[
        filtered_operational["operational_region"] == selected_region
    ]
    filtered_maintenance = filtered_maintenance[
        filtered_maintenance["operational_region"] == selected_region
    ]

if selected_risk != "All":
    filtered_operational = filtered_operational[
        filtered_operational["maintenance_risk"] == selected_risk
    ]
    filtered_maintenance = filtered_maintenance[
        filtered_maintenance["maintenance_risk"] == selected_risk
    ]

st.sidebar.metric("Ships Selected", len(filtered_operational))


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Efficiency",
    f"{filtered_operational['avg_efficiency'].mean():.2f}%"
)

col2.metric(
    "Average Delay",
    f"{filtered_operational['avg_delay'].mean():.2f} hrs"
)

col3.metric(
    "Average Fuel",
    f"{filtered_operational['avg_fuel'].mean():.2f} tons"
)

col4.metric(
    "Maintenance Cost",
    f"${filtered_maintenance['total_cost'].sum():,.0f}"
)

st.divider()

tab1, tab2, tab3, tab4 = st.tabs([
    "Operational",
    "Maintenance",
    "Crew",
    "Incidents & Training"
])


with tab1:
    st.subheader("Operational Performance")

    c1, c2 = st.columns(2)

    top_efficiency = filtered_operational.sort_values(
        "avg_efficiency",
        ascending=False
    ).head(10)

    fig1 = px.bar(
        top_efficiency,
        x="Ship_name",
        y="avg_efficiency",
        color="operational_region",
        title="Top 10 Ships by Operational Efficiency",
        labels={
            "Ship_name": "Ship",
            "avg_efficiency": "Average Efficiency (%)",
            "operational_region": "Region"
        },
        text_auto=".2f"
    )
    fig1.update_layout(xaxis_tickangle=-35)
    c1.plotly_chart(fig1, use_container_width=True)

    region_delay = filtered_operational.groupby(
        "operational_region",
        as_index=False
    )["avg_delay"].mean().sort_values("avg_delay", ascending=False)

    fig2 = px.bar(
        region_delay,
        x="operational_region",
        y="avg_delay",
        title="Average Delay by Region",
        labels={
            "operational_region": "Region",
            "avg_delay": "Average Delay Hours"
        },
        text_auto=".2f"
    )
    c2.plotly_chart(fig2, use_container_width=True)

    fig3 = px.scatter(
        filtered_operational,
        x="avg_fuel",
        y="avg_emissions",
        color="operational_region",
        hover_name="Ship_name",
        title="Fuel Consumption vs CO2 Emissions",
        labels={
            "avg_fuel": "Average Fuel Consumption",
            "avg_emissions": "Average CO2 Emissions",
            "operational_region": "Region"
        }
    )
    st.plotly_chart(fig3, use_container_width=True)


with tab2:
    st.subheader("Maintenance Analytics")

    c1, c2 = st.columns(2)

    top_cost = filtered_maintenance.sort_values(
        "total_cost",
        ascending=False
    ).head(10)

    fig4 = px.bar(
        top_cost,
        x="Ship_name",
        y="total_cost",
        color="maintenance_risk",
        title="Top 10 Ships by Maintenance Cost",
        labels={
            "Ship_name": "Ship",
            "total_cost": "Total Maintenance Cost",
            "maintenance_risk": "Risk"
        }
    )
    fig4.update_layout(xaxis_tickangle=-35)
    c1.plotly_chart(fig4, use_container_width=True)

    fig5 = px.scatter(
        filtered_maintenance,
        x="total_cost",
        y="avg_downtime",
        color="maintenance_risk",
        hover_name="Ship_name",
        title="Maintenance Cost vs Downtime",
        labels={
            "total_cost": "Total Maintenance Cost",
            "avg_downtime": "Average Downtime Days",
            "maintenance_risk": "Risk"
        }
    )
    c2.plotly_chart(fig5, use_container_width=True)

    risk_cost = filtered_maintenance.groupby(
        "maintenance_risk",
        as_index=False
    )["total_cost"].sum()

    fig6 = px.pie(
        risk_cost,
        names="maintenance_risk",
        values="total_cost",
        title="Maintenance Cost Share by Risk Level"
    )
    st.plotly_chart(fig6, use_container_width=True)


with tab3:
    st.subheader("Crew Analytics")

    c1, c2 = st.columns(2)

    role_summary = crew.groupby(
        "role",
        as_index=False
    )["total_crew"].sum().sort_values(
        "total_crew",
        ascending=False
    ).head(10)

    fig7 = px.bar(
        role_summary,
        x="role",
        y="total_crew",
        title="Crew Distribution by Role",
        labels={
            "role": "Role",
            "total_crew": "Crew Count"
        },
        text_auto=True
    )
    fig7.update_layout(xaxis_tickangle=-35)
    c1.plotly_chart(fig7, use_container_width=True)

    contract_summary = crew.groupby(
        "contract_type",
        as_index=False
    )["total_crew"].sum()

    fig8 = px.pie(
        contract_summary,
        names="contract_type",
        values="total_crew",
        title="Crew Contract Type Distribution"
    )
    c2.plotly_chart(fig8, use_container_width=True)

    fig9 = px.scatter(
        crew,
        x="avg_experience",
        y="avg_salary",
        size="total_crew",
        color="certification_level",
        hover_name="role",
        title="Experience vs Salary by Certification Level",
        labels={
            "avg_experience": "Average Experience",
            "avg_salary": "Average Salary",
            "certification_level": "Certification"
        }
    )
    st.plotly_chart(fig9, use_container_width=True)


with tab4:
    st.subheader("Incidents and Training")

    c1, c2 = st.columns(2)

    severity_summary = incidents.groupby(
        "severity",
        as_index=False
    )["total_incidents"].sum().sort_values(
        "total_incidents",
        ascending=False
    )

    fig10 = px.bar(
        severity_summary,
        x="severity",
        y="total_incidents",
        title="Incident Count by Severity",
        labels={
            "severity": "Severity",
            "total_incidents": "Incident Count"
        },
        text_auto=True
    )
    c1.plotly_chart(fig10, use_container_width=True)

    training_summary = training.groupby(
        "training_type",
        as_index=False
    )["avg_score"].mean().sort_values(
        "avg_score",
        ascending=False
    )

    fig11 = px.bar(
        training_summary,
        x="training_type",
        y="avg_score",
        title="Average Training Score by Training Type",
        labels={
            "training_type": "Training Type",
            "avg_score": "Average Score"
        },
        text_auto=".2f"
    )
    fig11.update_layout(xaxis_tickangle=-35)
    c2.plotly_chart(fig11, use_container_width=True)

    incident_type_summary = incidents.groupby(
        "incident_type",
        as_index=False
    )["total_incidents"].sum().sort_values(
        "total_incidents",
        ascending=False
    ).head(10)

    fig12 = px.bar(
        incident_type_summary,
        x="incident_type",
        y="total_incidents",
        title="Top Incident Types",
        labels={
            "incident_type": "Incident Type",
            "total_incidents": "Incident Count"
        },
        text_auto=True
    )
    fig12.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(fig12, use_container_width=True)


st.divider()
st.caption("Maritime Operations & Crew Analytics Platform")