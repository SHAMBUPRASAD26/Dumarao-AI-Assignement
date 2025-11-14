import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
import pandas as pd
from dotenv import load_dotenv

from app.role import Admin
from app.semantic_query import semantic_search_and_parse

load_dotenv()

st.title("📘 Dumroo Admin — FULL Semantic AI Query System")

grades = st.multiselect("Admin allowed grades", ["7", "8", "9"], default=["8"])
classes = st.multiselect("Admin allowed classes", ["A", "B", "C"], default=["A"])
regions = st.multiselect("Admin allowed regions", ["North", "South", "East", "West"], default=["North"])

admin = Admin("demo_admin", grades, classes, regions)

question = st.text_input("Ask your question:")

if st.button("Run"):
    if not question:
        st.warning("Please enter a question.")
    else:
        result = semantic_search_and_parse(question, admin)

        st.subheader(result["message"])

        df = result["data"]
        if df is not None and not df.empty:
            st.dataframe(df)
        else:
            st.info("No matching records found.")
