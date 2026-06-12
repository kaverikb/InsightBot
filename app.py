import streamlit as st
from pathlib import Path
from agents.intelligence_agent import generate_report

st.set_page_config(
    page_title="InsightBot",
    page_icon="📊",
    layout="wide"
)

st.title("📊 InsightBot")
st.subheader("AI Customer Intelligence Employee")

st.markdown("---")

json_files = list(Path("data/raw_reviews").glob("*.json"))

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Products Analyzed",
        len(json_files)
    )

with col2:
    st.metric(
        "Reviews Collected",
        len(json_files) * 5
    )

st.markdown("---")

st.markdown("""
### What InsightBot Does

- Monitors customer reviews
- Detects recurring pain points
- Identifies product opportunities
- Flags business risks
- Recommends actions for management
""")

if st.button("Generate Customer Intelligence Report"):

    with st.spinner("Analyzing customer feedback..."):

        report = generate_report()

    st.success("Report Generated")

    st.markdown("---")

    st.markdown(report)

    st.download_button(
        label="Download Report",
        data=report,
        file_name="customer_intelligence_report.txt"
    )