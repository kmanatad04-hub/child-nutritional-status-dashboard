import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Child Nutritional Status Dashboard",
    page_icon="🥗",
    layout="wide"
)

st.title("Child Nutritional Status Profile")
st.subheader("Interactive Decision Support Dashboard")
st.caption(
    "OPT Plus 2026 | Barangay Pulanglupa, Trento, Agusan del Sur"
)

# ---------------------------------------------------------
# SOURCE DATA
# Figures below are transcribed from the supplied OPT Plus
# 2026 barangay summary report. They are aggregate counts.
# ---------------------------------------------------------

estimated_children = 394
coverage = 86.5
reported_total = 341

age_data = pd.DataFrame({
    "Age Group": [
        "0–5 months", "6–11 months", "12–23 months",
        "24–35 months", "36–47 months", "48–59 months"
    ],
    "Children": [32, 20, 74, 86, 76, 53]
})

nutrition_data = pd.DataFrame([
    {"Indicator": "WFA", "Status": "Normal", "Children": 329, "Percent": 96.5},
    {"Indicator": "WFA", "Status": "Overweight", "Children": 4, "Percent": 1.2},
    {"Indicator": "WFA", "Status": "Underweight", "Children": 8, "Percent": 2.3},
    {"Indicator": "WFA", "Status": "Severely underweight", "Children": 0, "Percent": 0.0},

    {"Indicator": "HFA", "Status": "Normal", "Children": 323, "Percent": 94.7},
    {"Indicator": "HFA", "Status": "Tall", "Children": 7, "Percent": 2.1},
    {"Indicator": "HFA", "Status": "Stunted", "Children": 11, "Percent": 3.2},
    {"Indicator": "HFA", "Status": "Severely stunted", "Children": 0, "Percent": 0.0},

    {"Indicator": "WFL/H", "Status": "Normal", "Children": 329, "Percent": 96.5},
    {"Indicator": "WFL/H", "Status": "Overweight", "Children": 8, "Percent": 2.3},
    {"Indicator": "WFL/H", "Status": "Obese", "Children": 4, "Percent": 1.2},
    {"Indicator": "WFL/H", "Status": "Moderately wasted", "Children": 0, "Percent": 0.0},
    {"Indicator": "WFL/H", "Status": "Severely wasted", "Children": 0, "Percent": 0.0},
])

# 0–23 month summary from the report's FIK column
under_2_data = pd.DataFrame([
    {"Indicator": "WFA", "Status": "Normal", "Children": 122, "Percent": 96.8},
    {"Indicator": "WFA", "Status": "Overweight", "Children": 4, "Percent": 3.2},
    {"Indicator": "WFA", "Status": "Underweight", "Children": 0, "Percent": 0.0},
    {"Indicator": "WFA", "Status": "Severely underweight", "Children": 0, "Percent": 0.0},

    {"Indicator": "HFA", "Status": "Normal", "Children": 120, "Percent": 95.2},
    {"Indicator": "HFA", "Status": "Tall", "Children": 5, "Percent": 4.0},
    {"Indicator": "HFA", "Status": "Stunted", "Children": 1, "Percent": 0.8},
    {"Indicator": "HFA", "Status": "Severely stunted", "Children": 0, "Percent": 0.0},

    {"Indicator": "WFL/H", "Status": "Normal", "Children": 119, "Percent": 94.4},
    {"Indicator": "WFL/H", "Status": "Overweight", "Children": 3, "Percent": 2.4},
    {"Indicator": "WFL/H", "Status": "Obese", "Children": 4, "Percent": 3.2},
    {"Indicator": "WFL/H", "Status": "Moderately wasted", "Children": 0, "Percent": 0.0},
    {"Indicator": "WFL/H", "Status": "Severely wasted", "Children": 0, "Percent": 0.0},
])

# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------
st.sidebar.header("Dashboard guide")
view = st.sidebar.radio(
    "Choose report view",
    ["Overview", "Overall nutritional status", "Children aged 0–23 months", "Data notes"]
)
st.sidebar.caption("Source: OPT Plus 2026 barangay summary report.")

# ---------------------------------------------------------
# OVERVIEW
# ---------------------------------------------------------
if view == "Overview":
    st.markdown("### Community profile")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Estimated children (0–59 months)", f"{estimated_children:,}")
    c2.metric("OPT Plus coverage", f"{coverage:.1f}%")
    c3.metric("Reported measurements", f"{reported_total:,}")
    c4.metric("Children affected by undernutrition", "15")

    c5, c6, c7 = st.columns(3)
    c5.metric("Children with overweight/obesity", "14")
    c6.metric("Children aged 0–23 months", "126")
    c7.metric("Mothers/caregivers (0–59 months)", "311")

    st.markdown("### Number of children by age group")
    fig_age = px.bar(
        age_data,
        x="Age Group",
        y="Children",
        text="Children",
        title="Reported children by age group (total: 341)"
    )
    fig_age.update_traces(textposition="outside")
    fig_age.update_layout(yaxis_title="Number of children", xaxis_title="Age group")
    st.plotly_chart(fig_age, use_container_width=True)

    st.info(
        "The report shows 341 children measured for each of the three "
        "nutritional indicators. The estimated population is 394 children "
        "aged 0–59 months."
    )

# ---------------------------------------------------------
# OVERALL NUTRITIONAL STATUS
# ---------------------------------------------------------
elif view == "Overall nutritional status":
    st.markdown("### Nutritional status of children aged 0–59 months")

    indicator = st.selectbox("Select indicator", ["WFA", "HFA", "WFL/H"])
    selected = nutrition_data[nutrition_data["Indicator"] == indicator].copy()

    total = int(selected["Children"].sum())
    st.metric(f"Total recorded under {indicator}", f"{total:,}")

    fig = px.bar(
        selected,
        x="Status",
        y="Children",
        text="Children",
        title=f"{indicator}: reported nutritional status"
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(
        xaxis_title="Status category",
        yaxis_title="Number of children",
        xaxis_tickangle=-20
    )
    st.plotly_chart(fig, use_container_width=True)

    display = selected[["Status", "Children", "Percent"]].copy()
    display["Percent"] = display["Percent"].map(lambda x: f"{x:.1f}%")
    st.dataframe(display, hide_index=True, use_container_width=True)

    st.caption(
        "WFA = Weight-for-Age; HFA = Height-for-Age; "
        "WFL/H = Weight-for-Length/Height."
    )

# ---------------------------------------------------------
# 0–23 MONTHS
# ---------------------------------------------------------
elif view == "Children aged 0–23 months":
    st.markdown("### Nutritional status of children aged 0–23 months")
    st.caption("Figures are transcribed from the report's FIK / 0–23 months columns.")

    indicator = st.selectbox("Select indicator", ["WFA", "HFA", "WFL/H"], key="under2")
    selected = under_2_data[under_2_data["Indicator"] == indicator].copy()

    st.metric(f"Total recorded under {indicator}", f"{int(selected['Children'].sum()):,}")

    fig = px.bar(
        selected,
        x="Status",
        y="Children",
        text="Children",
        title=f"{indicator}: children aged 0–23 months"
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(
        xaxis_title="Status category",
        yaxis_title="Number of children",
        xaxis_tickangle=-20
    )
    st.plotly_chart(fig, use_container_width=True)

    display = selected[["Status", "Children", "Percent"]].copy()
    display["Percent"] = display["Percent"].map(lambda x: f"{x:.1f}%")
    st.dataframe(display, hide_index=True, use_container_width=True)

# ---------------------------------------------------------
# DATA NOTES
# ---------------------------------------------------------
else:
    st.markdown("### Source and interpretation notes")
    st.write(
        "The dashboard is based on the aggregate OPT Plus 2026 report "
        "for Barangay Pulanglupa, Municipality of Trento, Agusan del Sur."
    )

    st.markdown("**Other figures printed in the report**")
    other_data = pd.DataFrame({
        "Reported item": [
            "Children aged 0–59 months affected by undernutrition",
            "Children aged 0–59 months with overweight/obesity",
            "Total children aged 0–23 months",
            "Mothers/caregivers of children aged 0–59 months",
            "Mothers/caregivers of children aged 0–23 months",
            "Children aged 0–23 months affected by undernutrition",
            "Children with weight but no height",
            "Children with height but no weight",
            "Children with missing information",
            "Children with repeated names",
            "Children older than 59 months",
            "Indigenous preschool children measured (0–59 months)"
        ],
        "Reported value": [15, 14, 126, 311, 123, 1, 0, 0, 1, 0, 0, 0]
    })
    st.dataframe(other_data, hide_index=True, use_container_width=True)

    st.warning(
        "The report is an aggregate summary. It does not provide individual "
        "child records, causes, or a basis for predicting an individual "
        "child's nutritional status. The dashboard presents descriptive "
        "information only and must not be used as a medical diagnosis."
    )

    st.markdown("**Data handling note**")
    st.write(
        "The three indicators each show a total of 341 measurements. "
        "The age-group counts also add up to 341. The report separately lists "
        "126 children aged 0–23 months and 123 mothers/caregivers for that "
        "age group; these are different reported measures and are not treated "
        "as interchangeable."
    )

st.divider()
st.caption(
    "Prepared for academic research and community nutrition program planning. "
    "All figures are presented as reported in OPT Plus 2026."
)
