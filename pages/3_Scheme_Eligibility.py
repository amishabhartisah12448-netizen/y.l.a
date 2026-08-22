import streamlit as st
from core.scheme_checker import check_eligibility

st.set_page_config(page_title="Scheme Eligibility", page_icon="✅")
st.title("Scheme Eligibility Check")

age = st.number_input("Age", min_value=0, max_value=120, value=28)
state = st.selectbox("State", ["Bihar", "Uttar Pradesh", "Maharashtra", "Other"])
occupation = st.selectbox("Occupation", ["Farmer", "Student", "Salaried", "Self-employed", "Other"])
income = st.number_input("Annual income (₹)", min_value=0, value=150000, step=10000)

if st.button("Check Eligibility", type="primary"):
    with st.spinner("Checking against known schemes..."):
        try:
            st.session_state.scheme_result = check_eligibility(age, state, occupation, income)
        except Exception as e:
            st.error(f"Something went wrong: {e}")

if st.session_state.get("scheme_result"):
    result = st.session_state.scheme_result

    st.subheader(result.get("scheme_name", "Eligibility Result"))
    verdict = result.get("verdict", "insufficient information")
    if verdict == "likely eligible":
        st.success(verdict.capitalize())
    elif verdict == "potentially eligible":
        st.info(verdict.capitalize())
    else:
        st.warning(verdict.capitalize())

    st.subheader("Conditions Met")
    for c in result.get("conditions_met", []):
        st.markdown(f"- ✅ {c}")

    st.subheader("Need to Verify")
    for c in result.get("conditions_missing", []):
        st.markdown(f"- ⚠ {c}")

    st.subheader("Required Documents")
    for d in result.get("required_documents", []):
        st.markdown(f"- {d}")

    st.subheader("Application Steps")
    for i, step in enumerate(result.get("application_steps", []), 1):
        st.markdown(f"{i}. {step}")

    st.subheader("Sources")
    for s in result.get("sources", []):
        st.caption(f"📄 {s.get('title')} — {s.get('reference', '')}")

    st.caption("⚠️ Based on the information provided. This is not a final legal determination of eligibility.")