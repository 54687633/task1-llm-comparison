import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="LLM Models Comparison",
    page_icon="🤖",
    layout="wide"
)

# Load project data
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


comparison, summary, quality, conclusion = load_data()

# Main title
st.title("🤖 LLM Models Comparison")
st.subheader("Artificial Intelligence & Machine Learning")

st.markdown("""
This project compares four Large Language Models
using the same questions.

Evaluation metrics:
- Answer Quality
- Input Tokens
- Output Tokens
- Response Time
""")

st.divider()

# Overview metrics
st.header("📊 Performance Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Models Compared", len(summary))

with col2:
    st.metric("Questions", comparison["Question"].nunique())

with col3:
    st.metric(
        "Highest Quality Score",
        f"{quality['Quality Score'].max():.2f}/5"
    )

st.divider()

# Summary table
st.header("📋 Models Performance")

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

# Performance charts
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

# Quality evaluation
st.header("⭐ Quality Evaluation")

st.dataframe(
    quality,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Quality ratings were manually evaluated based on "
    "Accuracy, Completeness, and Clarity."
)

st.divider()

# Questions and answers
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

    c1.metric("Input Tokens", int(row["Input Tokens"]))
    c2.metric("Output Tokens", int(row["Output Tokens"]))
    c3.metric("Response Time", f"{row['Response Time']} sec")

    st.write("Finish Reason:", row["Finish Reason"])

st.divider()

# Conclusion
st.header("📝 Project Conclusion")

st.write(
    "Four models were compared using the same three questions. "
    "The results show differences in quality, token usage, "
    "and response time."
)

st.info(
    "Gemini achieved the highest manually assigned quality score, "
    "while GPT-OSS-120B had the fastest average response time."
)

st.divider()

st.caption("LLM Models Comparison | Task 1")
