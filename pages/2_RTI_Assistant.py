import streamlit as st
from core.classifier import extract_rti_details
from core.doc_generator import draft_rti
from core.pdf_generator import generate_text_pdf

st.set_page_config(page_title="RTI Assistant", page_icon="📄")

st.title("📄 RTI Assistant")
st.caption("Turn a plain-language question into a properly formatted RTI application.")

if "rti_step" not in st.session_state:
    st.session_state.rti_step = 1

# ---- Step tracker ----
STEP_LABELS = ["Describe", "Review", "Draft Ready"]
cols = st.columns(3)
for i, label in enumerate(STEP_LABELS, start=1):
    with cols[i - 1]:
        if i < st.session_state.rti_step:
            st.markdown(f"**✅ {label}**")
        elif i == st.session_state.rti_step:
            st.markdown(f"**🔵 {label}**")
        else:
            st.markdown(f"⚪ {label}")
st.progress(st.session_state.rti_step / 3)
st.write("")

# ---- Step 1 ----
if st.session_state.rti_step == 1:
    with st.container(border=True):
        st.subheader("What information do you want?")
        st.caption("Describe it in plain language — department, dates, or ward number if you know them.")
        question = st.text_area("Your question", placeholder="How much was spent on road repairs in Ward 12 during 2025?", label_visibility="collapsed", height=100)

        continue_clicked = st.button("Continue →", type="primary", use_container_width=True, disabled=not question.strip())

    if continue_clicked:
        with st.spinner("Understanding your request..."):
            try:
                st.session_state.rti_details = extract_rti_details(question)
                st.session_state.rti_question = question
                st.session_state.rti_step = 2
                st.rerun()
            except Exception as e:
                st.error(f"Something went wrong: {e}")

# ---- Step 2 ----
elif st.session_state.rti_step == 2:
    d = st.session_state.rti_details
    with st.container(border=True):
        st.subheader("AI Understanding")
        col1, col2 = st.columns(2)
        col1.metric("Department", d.get('department', '—'))
        col2.metric("Location", d.get('location', '—'))
        st.write(f"**Information requested:** {d.get('information')}")
        st.write(f"**Time period:** {d.get('period')}")

        generate_clicked = st.button("Generate RTI Application →", type="primary", use_container_width=True)

    if generate_clicked:
        with st.spinner("Drafting your RTI application..."):
            st.session_state.rti_draft = draft_rti(d.get('department'), d.get('information'), d.get('period'), d.get('location'))
            st.session_state.rti_step = 3
            st.rerun()

    if st.button("← Back"):
        st.session_state.rti_step = 1
        st.rerun()

# ---- Step 3 ----
elif st.session_state.rti_step == 3:
    with st.container(border=True):
        st.subheader("Your RTI Application")
        st.caption("Use the copy icon in the top-right corner of the box below, or download it directly.")
        st.code(st.session_state.rti_draft, language=None)

        col1, col2 = st.columns(2)
        col1.download_button(
            "⬇️ Download as Text",
            data=st.session_state.rti_draft,
            file_name="rti_application.txt",
            mime="text/plain",
            use_container_width=True,
        )
        col2.download_button(
            "⬇️ Download as PDF",
            data=generate_text_pdf(st.session_state.rti_draft),
            file_name="rti_application.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

    if st.button("← Start Over", use_container_width=True):
        st.session_state.rti_step = 1
        st.rerun()