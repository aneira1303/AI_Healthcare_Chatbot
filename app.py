import streamlit as st
from services.healthcare_service import (
    get_healthcare_answer,
    analyze_medical_report,
)
from services.pdf_service import extract_text_from_pdf

st.set_page_config(
    page_title="AI Healthcare Chatbot",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------
# CSS
# ------------------------

st.markdown("""
<style>

.stApp{
    background:#F5F9FC;
}

.block-container{
    padding-top:2rem;
}

.header{

    background:linear-gradient(135deg,#0F9D58,#34A853);

    padding:40px;

    border-radius:20px;

    color:white;

    text-align:center;

    box-shadow:0 8px 25px rgba(0,0,0,.15);

    margin-bottom:25px;

}

.feature-card{

    background:white;

    border-radius:18px;

    padding:20px;

    text-align:center;

    box-shadow:0px 5px 15px rgba(0,0,0,.08);

}

.user-box{

    background:#DCFCE7;

    padding:18px;

    border-radius:15px;

    margin-top:15px;

    color:black;

}

.bot-box{

    background:white;

    padding:18px;

    border-radius:15px;

    border-left:6px solid #16A34A;

    margin-top:15px;

    color:black;

    box-shadow:0px 4px 12px rgba(0,0,0,.08);

}

.pdf-card{

    background:white;

    border-radius:15px;

    padding:20px;

    box-shadow:0px 5px 15px rgba(0,0,0,.08);

}

div[data-testid="stSidebar"]{

    background:#0F9D58;

}

div[data-testid="stSidebar"] *{

    color:white;

}

.stButton>button{

    background:#16A34A;

    color:white;

    border:none;

    border-radius:10px;

}

.stButton>button:hover{

    background:#0B8043;

}

</style>
""", unsafe_allow_html=True)

# ------------------------
# Session
# ------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------
# Sidebar
# ------------------------

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/hospital-3.png",
        width=90
    )

    st.title("Healthcare AI")

    st.success("🟢 AI Online")

    st.markdown("---")

    st.subheader("📌 Features")

    st.markdown("""
✅ AI Healthcare Chatbot

✅ Internet Search

✅ Medicine Information

✅ Disease Information

✅ Symptom Checker

✅ PDF Report Analysis

✅ Chat History
""")

    st.markdown("---")

    uploaded_pdf = st.file_uploader(
        "📄 Upload Medical Report",
        type=["pdf"]
    )

    st.markdown("---")

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    st.markdown("---")

    st.warning("""
⚠ This chatbot provides educational information only.

Always consult a qualified doctor before making medical decisions.
""")

# ------------------------
# Header
# ------------------------

st.markdown("""
<div class="header">

<h1>🏥 AI Healthcare Chatbot</h1>

<h3>Your Personal AI Medical Assistant</h3>

<p>
Ask healthcare questions • Upload Medical Reports • Internet Search
</p>

</div>
""", unsafe_allow_html=True)

# ------------------------
# Welcome Cards
# ------------------------

if len(st.session_state.messages) == 0:

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.markdown("""
<div class='feature-card'>
<h2>🩺</h2>
<h4>Symptoms</h4>
Check disease symptoms
</div>
""", unsafe_allow_html=True)

    with c2:

        st.markdown("""
<div class='feature-card'>
<h2>💊</h2>
<h4>Medicines</h4>
Medicine Information
</div>
""", unsafe_allow_html=True)

    with c3:

        st.markdown("""
<div class='feature-card'>
<h2>📄</h2>
<h4>Medical Reports</h4>
Analyze PDF Reports
</div>
""", unsafe_allow_html=True)

    with c4:

        st.markdown("""
<div class='feature-card'>
<h2>🌐</h2>
<h4>Internet Search</h4>
Latest Healthcare Information
</div>
""", unsafe_allow_html=True)

st.write("")

# ==========================================================
# 📄 PDF REPORT ANALYSIS
# ==========================================================

if uploaded_pdf is not None:

    st.markdown("## 📄 Medical Report Analysis")

    with st.spinner("📖 Reading medical report..."):

        try:
            report_text = extract_text_from_pdf(uploaded_pdf)

            st.success("✅ PDF uploaded successfully!")

            with st.expander("📄 View Extracted Report"):

                st.text(report_text)

            if st.button("🩺 Analyze Medical Report", use_container_width=True):

                with st.spinner("🤖 AI is analyzing your report..."):

                    analysis = analyze_medical_report(report_text)

                st.markdown("## 🤖 AI Report Analysis")

                st.markdown(analysis)

        except Exception as e:

            st.error(f"❌ Unable to read PDF.\n\n{e}")

st.divider()

# ==========================================================
# 💬 CHAT HISTORY
# ==========================================================

for message in st.session_state.messages:

    if message["role"] == "user":

        st.markdown(
            f"""
<div class="user-box">

👤 <b>You</b><br><br>

{message["content"]}

</div>
""",
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            f"""
<div class="bot-box">

🤖 <b>Healthcare Assistant</b><br><br>

{message["content"]}

</div>
""",
            unsafe_allow_html=True,
        )

# ==========================================================
# 💬 CHAT INPUT
# ==========================================================

question = st.chat_input(
    "💬 Ask your healthcare question..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.spinner("🔍 Searching medical information..."):

        try:

            answer, internet_result = get_healthcare_answer(question)

        except Exception as e:

            answer = f"❌ {str(e)}"

            internet_result = ""

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    if internet_result:

        with st.expander("🌐 Internet Search Results"):

            st.write(internet_result)

    st.rerun()