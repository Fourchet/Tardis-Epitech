import streamlit as st

#DASHBOARD INIT PAGES

pages = {
    "Trains Dataset": [
        st.Page("dashboard_graphs.py", title="Graphs"),
        st.Page("dashboard_predictions.py", title="Predictions"),
    ]
}

pg = st.navigation(pages, position="top")
pg.run()