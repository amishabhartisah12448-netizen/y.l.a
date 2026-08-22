import streamlit as st
from core.notice_explainer import explain_notice

st.set_page_config(page_title="Notice Explainer", page_icon="📋")

st.title("📋 Notice Explainer")
st.caption("Upload a government notice or letter — get a plain-language explanation.")

with st.container(border=True):
    uploaded = st.file_uploader("Upload PDF", type="pdf")
    explain_clicked = st.button("Explain This Notice", type="primary", use_container_width=True, disabled=not uploaded)

if uploaded and explain_clicked:
    with st.spinner("Reading and explaining the notice..."):
        try:
            st.session_state.notice_result = explain_notice(uploaded)
        except Exception as e:
            st.error(f"Something went wrong: {e}")

if st.session_state.get("notice_result"):
    result = st.session_state.notice_result

    st.divider()

    with st.container(border=True):
        st.subheader("What This Notice Means")
        st.write(result.get("explanation", ""))

    with st.container(border=True):
        st.subheader("Important Dates")
        for d in result.get("important_dates", []):
            st.markdown(f"- 📅 {d}")
        st.subheader("What You Need To Do")
        for i, a in enumerate(result.get("required_actions", []), 1):
            st.markdown(f"{i}. {a}")

    with st.container(border=True):
        st.subheader("Documents Required")
        for d in result.get("documents_required", []):
            st.markdown(f"- {d}")

    if result.get("warnings"):
        with st.container(border=True):
            st.subheader("⚠ Important Notes")
            for w in result["warnings"]:
                st.warning(w)

    st.caption("⚠️ This is civic guidance, not a substitute for professional legal advice.")