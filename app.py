import streamlit as st

st.set_page_config(page_title="NyayaSetu", page_icon="⚖️", layout="centered")

st.title("⚖️ NyayaSetu")
st.caption("Understand your rights. Take action.")

st.subheader("How can we help you today?")
st.text_area("Describe your problem", placeholder="e.g. My landlord has not returned my security deposit.")

col1, col2 = st.columns(2)
col1.button("🎤 Speak")
col2.button("Analyze Problem", type="primary")

st.divider()
st.subheader("Popular Services")

c1, c2 = st.columns(2)
c1.page_link("pages/1_Rights_Navigator.py", label="⚖️ Rights Navigator")
c2.page_link("pages/2_RTI_Assistant.py", label="📄 RTI Assistant")

c3, c4 = st.columns(2)
c3.page_link("pages/3_Scheme_Eligibility.py", label="✅ Scheme Check")
c4.page_link("pages/4_Notice_Explainer.py", label="📋 Explain a Notice")

st.divider()
st.caption("Trusted civic guidance — based on official government information")