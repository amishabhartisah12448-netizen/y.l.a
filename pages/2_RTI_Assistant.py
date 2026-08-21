import streamlit as st
from core.classifier import extract_rti_details
from core.doc_generator import draft_rti

st.set_page_config(page_title="RTI Assistant", page_icon="📄")
st.title("RTI Assistant")

if "rti_step" not in st.session_state:
    st.session_state.rti_step = 1

if st.session_state.rti_step == 1:
    st.subheader("What information do you want?")
    question = st.text_area("Your question", placeholder="How much was spent on road repairs in Ward 12 during 2025?")
    if st.button("Continue", type="primary") and question.strip():
        with st.spinner("Understanding your request..."):
            try:
                st.session_state.rti_details = extract_rti_details(question)
                st.session_state.rti_question = question
                st.session_state.rti_step = 2
                st.rerun()
            except Exception as e:
                st.error(f"Something went wrong: {e}")

elif st.session_state.rti_step == 2:
    d = st.session_state.rti_details
    st.subheader("AI Understanding")
    st.write(f"**Department:** {d.get('department')}")
    st.write(f"**Information:** {d.get('information')}")
    st.write(f"**Period:** {d.get('period')}")
    st.write(f"**Location:** {d.get('location')}")
    if st.button("Generate RTI", type="primary"):
        with st.spinner("Drafting your RTI application..."):
            st.session_state.rti_draft = draft_rti(d.get('department'), d.get('information'), d.get('period'), d.get('location'))
            st.session_state.rti_step = 3
            st.rerun()

elif st.session_state.rti_step == 3:
    st.subheader("RTI Application")
    st.text_area("Draft", height=300, value=st.session_state.rti_draft)
    c1, c2 = st.columns(2)
    c1.button("Copy")
    c2.button("Download PDF (Day 4)")
    if st.button("← Start over"):
        st.session_state.rti_step = 1
        st.rerun()