import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Student Mental Health Dashboard",
    page_icon="🧠",
    layout="wide"
)

# ----------------------
# Load Dataset
# ----------------------

@st.cache_data
def load_data():

    df = pd.read_csv("Student Mental health.csv")

    df.columns = [
        "Timestamp",
        "Gender",
        "Age",
        "Course",
        "StudyYear",
        "CGPA",
        "MaritalStatus",
        "Depression",
        "Anxiety",
        "PanicAttack",
        "Treatment"
    ]

    df["Age"] = pd.to_numeric(
        df["Age"],
        errors="coerce"
    )

    return df

df = load_data()

# ----------------------
# Header
# ----------------------

st.title("🧠 Student Mental Health Analytics")
st.markdown("Deep Analytics Dashboard using Streamlit")

# ----------------------
# Sidebar Filters
# ----------------------

st.sidebar.header("Filters")

gender = st.sidebar.multiselect(
    "Gender",
    df["Gender"].dropna().unique(),
    default=df["Gender"].dropna().unique()
)

study = st.sidebar.multiselect(
    "Study Year",
    df["StudyYear"].dropna().unique(),
    default=df["StudyYear"].dropna().unique()
)

filtered = df[
    (df["Gender"].isin(gender)) &
    (df["StudyYear"].isin(study))
]

# ----------------------
# KPI Cards
# ----------------------

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric(
        "Students",
        len(filtered)
    )

with c2:
    dep = (
        filtered["Depression"]=="Yes"
    ).sum()

    st.metric(
        "Depression Cases",
        dep
    )

with c3:

    anx = (
        filtered["Anxiety"]=="Yes"
    ).sum()

    st.metric(
        "Anxiety Cases",
        anx
    )

with c4:

    panic = (
        filtered["PanicAttack"]=="Yes"
    ).sum()

    st.metric(
        "Panic Attack",
        panic
    )

st.divider()

tabs = st.tabs([
    "Demographics",
    "Mental Health",
    "Academic",
    "Insights"
])

# ----------------------
# DEMOGRAPHICS
# ----------------------

with tabs[0]:

    col1,col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            filtered,
            x="Age",
            nbins=15,
            title="Age Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.pie(
            filtered,
            names="Gender",
            title="Gender Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ----------------------
# Mental Health
# ----------------------

with tabs[1]:

    mh = pd.DataFrame({

        "Condition":[
            "Depression",
            "Anxiety",
            "Panic Attack"
        ],

        "Count":[

            (filtered["Depression"]=="Yes").sum(),

            (filtered["Anxiety"]=="Yes").sum(),

            (filtered["PanicAttack"]=="Yes").sum()

        ]
    })

    fig = px.bar(
        mh,
        x="Condition",
        y="Count",
        title="Mental Health Indicators"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    fig = px.sunburst(
        filtered,
        path=[
            "Gender",
            "Depression",
            "Anxiety"
        ],
        title="Mental Health Hierarchy"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ----------------------
# Academic Analytics
# ----------------------

with tabs[2]:

    fig = px.histogram(
        filtered,
        x="CGPA",
        title="CGPA Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    fig = px.bar(
        filtered["Course"]
        .value_counts()
        .reset_index(),
        x="Course",
        y="count",
        title="Course Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ----------------------
# Insights
# ----------------------

with tabs[3]:

    depression_rate = round(
        (
            (filtered["Depression"]=="Yes").sum()
            /
            len(filtered)
        )*100,
        1
    )

    anxiety_rate = round(
        (
            (filtered["Anxiety"]=="Yes").sum()
            /
            len(filtered)
        )*100,
        1
    )

    st.success(f"""

Total Students: {len(filtered)}

Depression Rate: {depression_rate}%

Anxiety Rate: {anxiety_rate}%

Average Age: {round(filtered['Age'].mean(),1)}

Most Common Course:
{filtered['Course'].mode()[0]}

""")

    st.dataframe(filtered)
