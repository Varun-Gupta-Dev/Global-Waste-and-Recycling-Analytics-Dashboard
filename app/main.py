import streamlit as st


st.set_page_config(
    page_title="Global Waste & Recycling Analytics",
    layout="wide",
)


st.title("Global Waste & Recycling Analytics Dashboard")

st.write(
    "This dashboard will explore municipal solid waste generation, recycling, "
    "and disposal patterns using public sustainability datasets."
)

st.info(
    "Phase 1 is ready: the project structure is set up. Next, we will add the "
    "dataset and build the first data explorer."
)

st.subheader("What this project will answer")

st.markdown(
    """
- Which countries or regions generate more municipal solid waste?
- How does waste generation differ per person?
- Which waste treatment methods are most common?
- What sustainability lessons can we draw from the data?
"""
)
