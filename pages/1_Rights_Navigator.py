import streamlit as st
from core.classifier import classify
from core.action_planner import get_action_plan
from core.doc_generator import draft_complaint

st.set_page_config(page_title="Rights Navigator", page_icon="⚖️")
st.title("NyayaSetu Assistant")

problem = st.text_input("Your problem", value="My landlord has not returned my security deposit.")

if st.button("Analyze", type="primary") and problem.strip():
    with st.spinner("Understanding your problem..."):
        try:
            st.session_state.rn_classification = classify(problem)
            st.session_state.rn_plan = get_action_plan(problem)
            st.session_state.rn_problem = problem
        except Exception as e:
            st.error(f"Something went wrong: {e}")

if st.session_state.get("rn_plan"):
    classification = st.session_state.rn_classification
    plan = st.session_state.rn_plan

    st.subheader("Understanding")
    col1, col2 = st.columns(2)
    col1.metric("Issue", classification.get("issue_short", "—"))
    col2.metric("Location", classification.get("location", "—"))
    st.write(plan.get("summary", ""))

    st.subheader("Your Possible Options")
    for r in plan.get("rights", []):
        st.markdown(f"- ✅ {r}")

    st.subheader("Documents You May Need")
    for d in plan.get("documents", []):
        st.checkbox(d)

    st.subheader("Authority to Approach")
    st.write(plan.get("authority", "Not specified"))

    st.subheader("Your Action Plan")
    for i, step in enumerate(plan.get("action_plan", []), 1):
        st.markdown(f"{i}. {step}")

    if plan.get("warnings"):
        st.subheader("⚠ Please Note")
        for w in plan["warnings"]:
            st.warning(w)

    st.subheader("Sources")
    for s in plan.get("sources", []):
        st.caption(f"📄 {s.get('title')} — {s.get('reference', '')}")

    st.divider()
    if st.button("Generate Complaint"):
        with st.spinner("Drafting..."):
            complaint = draft_complaint(st.session_state.rn_problem, plan.get("authority", ""), plan.get("action_plan", []))
            st.text_area("Draft Complaint", value=complaint, height=300)

    st.caption("⚠️ This is civic guidance, not a substitute for professional legal advice. Verify important decisions using the linked official source or a qualified professional.")