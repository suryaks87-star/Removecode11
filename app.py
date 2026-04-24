import streamlit as st
import pandas as pd

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Smart Quiz App", page_icon="🎯", layout="centered")

# -------------------- LIGHT THEME CSS --------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #e3f2fd, #ffffff);
}

/* Title */
h1 {
    text-align: center;
    color: #1565c0;
    font-weight: bold;
}

/* Card */
.card {
    background-color: #ffffff;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 6px 15px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}

/* Buttons */
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    border: none;
}

.stButton>button:hover {
    background-color: #45a049;
}

/* Answer */
.answer {
    background-color: #fff3cd;
    padding: 12px;
    border-radius: 10px;
    color: #333;
    font-weight: bold;
    margin-top: 10px;
    border-left: 5px solid #ffc107;
}

</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown("<h1>🎯 Surya's Smart Quiz App</h1>", unsafe_allow_html=True)
st.caption("Learn • Play • Grow")

# -------------------- FILE UPLOAD --------------------
uploaded_file = st.file_uploader("📂 Upload Excel File", type=["xlsx"])

# -------------------- QUIZ --------------------
if uploaded_file:
    try:
        df = pd.read_excel(uploaded_file)
    except:
        st.error("⚠️ Please upload a valid Excel file")
        st.stop()

    if "Question" not in df.columns or "Answer" not in df.columns:
        st.error("Excel must contain 'Question' and 'Answer' columns")
        st.stop()

    if "index" not in st.session_state:
        st.session_state.index = 0

    if st.session_state.index >= len(df):
        st.success("🎉 Quiz Completed!")
        if st.button("Restart"):
            st.session_state.index = 0
            st.rerun()
    else:
        row = df.iloc[st.session_state.index]

        # Question Card
        st.markdown(f"""
        <div class="card">
            <h3>Question {st.session_state.index + 1}</h3>
            <p style="font-size:18px;">{row['Question']}</p>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            show = st.button("👀 Show Answer")

        with col2:
            next_q = st.button("➡️ Next")

        if show:
            st.markdown(f"""
            <div class="answer">
                ✅ {row['Answer']}
            </div>
            """, unsafe_allow_html=True)

        if next_q:
            st.session_state.index += 1
            st.rerun()

else:
    st.info("⬆️ Upload your Excel file to begin")
