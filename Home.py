import streamlit as st
import os
import streamlit as st

if not os.path.exists("chroma_db"):
    with st.spinner("Setting up knowledge base for the first time — this may take a minute..."):
        from scripts.ingest import ingest
        ingest()
st.set_page_config(page_title="Home", page_icon="⚖️", layout="centered")

# ---- Hero ----
st.title("⚖️ Y.L.A")
st.caption("Your Legal Advisor")

st.markdown(
    """
Citizens have real rights and entitlements — as tenants, consumers and RTI applicants — that often go unused simply because the language and process
are intimidating, and the right information is scattered across PDFs, notices, and portals
that weren't built to solve *your* specific problem quickly.

**Y.L.A turns bureaucratic complexity into a clear, guided path** — grounded in real
government documents, not guesswork.
"""
)

st.divider()

# ---- Main query box ----
st.subheader("How can we help you today?")
problem = st.text_area("Describe your problem", placeholder="e.g. My landlord has not returned my security deposit.")

if st.button("Analyze Problem", type="primary", use_container_width=True):
    if problem.strip():
        st.session_state.rn_prefill = problem
        st.switch_page("pages/1_Rights_Navigator.py")
    else:
        st.warning("Please describe your problem first.")

st.divider()

# ---- Services, stacked one after another ----
st.subheader("What Y.L.A Does")

services = [
    ("⚖️", "Rights Navigator", "Explains what you can do about a tenant, consumer, or workplace dispute — grounded in official Acts.", "pages/1_Rights_Navigator.py"),
    ("📄", "RTI Drafting Agent", "Converts a plain-language question into a properly formatted RTI application.", "pages/2_RTI_Assistant.py"),
    ("📋", "Notice Explainer", "Upload a government notice — get a plain-language explanation of what it means.", "pages/4_Notice_Explainer.py"),
]

for icon, title, desc, page in services:
    with st.container(border=True):
        st.markdown(f"### {icon} {title}")
        st.caption(desc)
        st.page_link(page, label="Open →")

with st.expander("🔭 On the roadmap"):
    st.markdown(
        """
- **Conversational Form-Filler** — an interview-style flow that auto-populates official application forms.
- **Broader legal coverage** — expanding beyond tenant/consumer/RTI into labor and criminal-procedure basics.
"""
    )

st.divider()
st.caption("Built for: Civic Tech, Legal Access & Government Transparency — grounded in official government information.")