import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR / "dashboard"))

import streamlit as st
from charts import issue_type_chart, severity_pie, timeline_chart
from db import load_table


st.set_page_config(
    page_title="Pharma Intelligence Dashboard",
    layout="wide"
)

st.title("💊 Pharma Launch Intelligence Dashboard")

issues = load_table("issues")
clusters = load_table("issue_clusters")
root_causes = load_table("root_causes")

# --------------------------------------------------
# KPI ROW
# --------------------------------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Issues", len(issues))
c2.metric("Active Clusters", clusters["cluster_id"].nunique())
c3.metric("High Severity", len(issues[issues.severity == "High"]))
c4.metric("Products", issues["product"].nunique())

st.divider()

# --------------------------------------------------
# Charts
# --------------------------------------------------

st.subheader("📊 Issue Analytics")

col1, col2 = st.columns(2)
col1.plotly_chart(issue_type_chart(issues), use_container_width=True)
col2.plotly_chart(severity_pie(issues), use_container_width=True)

st.plotly_chart(timeline_chart(issues), use_container_width=True)

# --------------------------------------------------
# Root Cause Table
# --------------------------------------------------

st.subheader("🧠 Root Cause Analysis")

st.dataframe(
    root_causes[[
        "product",
        "issue_type",
        "confidence",
        "root_cause"
    ]],
    use_container_width=True
)

# --------------------------------------------------
# Evidence Viewer
# --------------------------------------------------

st.subheader("📄 Raw Evidence")

selected = st.selectbox(
    "Select Issue",
    issues.index
)

st.write(issues.loc[selected]["description"])
