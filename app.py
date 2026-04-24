import streamlit as st
import pandas as pd

st.title("📘 Quiz App")

uploaded_file = st.file_uploader("Upload your Excel file", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    if "Question" in df.columns and "Answer" in df.columns:
        
        if "index" not in st.session_state:
            st.session_state.index = 0

        if st.session_state.index < len(df):
            row = df.iloc[st.session_state.index]

            st.subheader(f"Question {st.session_state.index + 1}")
            st.write(row["Question"])

            if st.button("Show Answer"):
                st.success(row["Answer"])

            if st.button("Next Question"):
                st.session_state.index += 1
                st.rerun()
        else:
            st.write("🎉 Quiz Completed!")
    else:
        st.error("Excel must have 'Question' and 'Answer' columns.")
