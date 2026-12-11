import streamlit as st
import pandas as pd

# =====================================
# 1. Page Configuration
# =====================================

st.set_page_config(
    page_title="LLM Models Comparison",
    page_icon="🤖",
    layout="wide"
)

# =====================================
# 2. Load Excel Data
# =====================================

@st.cache_data
def load_data():

    comparison = pd.read_excel(
        "Task1_Final_Results.xlsx",
        sheet_name="Comparison"
    )

    summary = pd.read_excel(
        "Task1_Final_Results.xlsx",
        sheet_name="Summary"
    )

    quality = pd.read_excel(
        "Task1_Final_Results.xlsx",
        sheet_name="Quality"
    )

    conclusion = pd.read_excel(
        "Task1_Final_Results.xlsx",
        sheet_name="Conclusion"
    )

    return comparison, summary, quality, conclusion


try:
    comparison, summary, quality, conclusion = load_data()

except Exception as e:
    st.error(f"Error loading project data: {e}")
    st.stop()


# =====================================
# 3. Main Title
# =====================================

st.title("🤖 LLM Models Comparison")

st.subheader("Artificial Intelligence & Machine Learning")

st.markdown("""
This project compares four Large Language Models
using the same three questions.

Evaluation Metrics:

- Answer Quality
- Input Tokens
- Output Tokens
- Response Time
""")

st.divider()


# =====================================
# 4. Performance Overview
# =====================================

st.header("📊 Performance Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Models Compared",
        len(summary)
    )

with col2:
    st.metric(
        "Questions",
        comparison["Question"].nunique()
    )

with col3:
    st.metric(
        "Highest Quality Score",
        f"{quality['Quality Score'].max():.2f}/5"
    )

st.divider()


# =====================================
# 5. Models Performance Table
# =====================================

st.header("📋 Models Performance")

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.divider()


# =====================================
# 6. Performance Charts
# =====================================

st.header("📈 Performance Charts")

chart1, chart2 = st.columns(2)

with chart1:

    st.subheader("Response Time")

    st.bar_chart(
        summary.set_index("Model")["Response Time"]
    )

with chart2:

    st.subheader("Output Tokens")

    st.bar_chart(
        summary.set_index("Model")["Output Tokens"]
    )


st.subheader("Quality Scores")

st.bar_chart(
    quality.set_index("Model")["Quality Score"]
)

st.divider()


# =====================================
# 7. Quality Evaluation
# =====================================

st.header("⭐ Quality Evaluation")

st.dataframe(
    quality,
    use_container_width=True,
    hide_index=True
)

st.caption("""
Quality ratings were manually evaluated based on:
Accuracy, Completeness, and Clarity.
""")

st.divider()


# =====================================
# 8. Questions and Answers
# =====================================

st.header("💬 Questions & Answers")

selected_question = st.selectbox(
    "Choose a question:",
    comparison["Question"].dropna().unique()
)

selected_model = st.selectbox(
    "Choose a model:",
    comparison["Model"].dropna().unique()
)

selected_answer = comparison[
    (comparison["Question"] == selected_question) &
    (comparison["Model"] == selected_model)
]

if not selected_answer.empty:

    row = selected_answer.iloc[0]

    st.subheader("Model Answer")

    st.write(row["Answer"])

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Input Tokens",
        int(row["Input Tokens"])
    )

    c2.metric(
        "Output Tokens",
        int(row["Output Tokens"])
    )

    c3.metric(
        "Response Time",
        f"{row['Response Time']} sec"
    )

    st.write(
        "Finish Reason:",
        row["Finish Reason"]
    )

st.divider()
# =====================================
# 9. Project Conclusion
# =====================================

st.header("📝 Project Conclusion")

conclusion_text = conclusion["Conclusion"].dropna()

if not conclusion_text.empty:

    st.write(conclusion_text.iloc[0])

else:

    st.warning("No conclusion available.")

st.divider()


# =====================================
# 10. Footer
# =====================================

st.caption(
    "LLM Models Comparison | Task 1"
)
