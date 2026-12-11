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
