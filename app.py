import streamlit as st
import pandas as pd

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Smart Quiz App", page_icon="🧠", layout="centered")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* Title */
h1 {
    text-align: center;
    color: white;
}

/* Card style */
.card {
    background-color: rgba(255, 255, 255, 0.08);
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.3);
    margin-bottom: 20px;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(45deg, #6C63FF, #00C9FF);
    color: white;
    border-radius: 25px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    border: none;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.05);
}

/* Answer box */
.answer {
    background-color: #00C9A7;
    padding: 12px;
    border-radius: 10px;
    color: black;
    font-weight: bold;
    margin-top: 10px;
}

/* Upload box */
.css-1cpxqw2 {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown("<h1>🚀 Smart Quiz App</h1>", unsafe_allow_html=True)
st.caption("Imagine • Learn • Play")

# -------------------- FILE UPLOAD --------------------
uploaded_file = st.file_uploader("📂 Upload Excel File", type=["xlsx"])

# -------------------- QUIZ LOGIC --------------------
if uploaded_file:
    try:
        df = pd.read_excel(uploaded_file)
    except Exception:
        st.error("⚠️ Please upload a valid Excel (.xlsx) file")
        st.stop()

    # Check columns
    if "Question" not in df.columns or "Answer" not in df.columns:
        st.error("Excel must contain 'Question' and 'Answer' columns")
        st.stop()

    # Initialize session state
    if "index" not in st.session_state:
        st.session_state.index = 0

    # Quiz end
    if st.session_state.index >= len(df):
        st.success("🎉 Quiz Completed!")
        if st.button("Restart Quiz"):
            st.session_state.index = 0
            st.rerun()
    else:
        row = df.iloc[st.session_state.index]

        # Display question card
        st.markdown(f"""
        <div class="card">
            <h3>Question {st.session_state.index + 1}</h3>
            <p style="font-size:18px;">{row['Question']}</p>
        </div>
        """, unsafe_allow_html=True)

        # Buttons
        col1, col2 = st.columns(2)

        with col1:
            show = st.button("👀 Show Answer")

        with col2:
            next_q = st.button("➡️ Next")

        # Show answer
        if show:
            st.markdown(f"""
            <div class="answer">
                ✅ {row['Answer']}
            </div>
            """, unsafe_allow_html=True)

        # Next question
        if next_q:
            st.session_state.index += 1
            st.rerun()

else:
    st.info("⬆️ Upload an Excel file to start the quiz")
