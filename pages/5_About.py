import streamlit as st

st.set_page_config(page_title="About", page_icon="ℹ️")

st.title("⚖️ About Y.L.A")
st.caption("Your Legal Advisor")

st.markdown("""
Citizens have real rights and entitlements — as tenants, consumers and RTI applicants —
that often go unused simply because the language and process are intimidating, and the
right information is scattered across PDFs, notices, and portals that weren't built to
solve your specific problem quickly.

Y.L.A turns bureaucratic complexity into a clear, guided path — grounded in real
government documents, not guesswork.
""")

st.divider()

st.subheader("🏆 Hackathon")
st.write("Built for **OOSC 4.0**, hosted at **IIIT Allahabad (IIITA)**.")

st.divider()

st.subheader("👥 Team")

team = [
    {"name": "Anant Singh Bisht", "roll": "MCS2026006"},
    {"name": "Abhishek Kumar", "roll": "MCS2026013"},
    {"name": "Amisha Bharti", "roll": "MCS2026008"},
]

cols = st.columns(3)
for col, member in zip(cols, team):
    with col:
        st.markdown(f"**{member['name']}**")
        st.caption(member["roll"])

st.write("Students of the **Department of Electronics and Communication Engineering (ECE)** — Communication and Signal Processing")

st.divider()
st.caption("⚠️ Y.L.A provides civic guidance based on official government information. It is not a substitute for professional legal advice.")