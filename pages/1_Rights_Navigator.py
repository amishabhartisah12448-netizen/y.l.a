import streamlit as st
from core.classifier import classify
from core.action_planner import get_action_plan
from core.general_legal import get_general_guidance
from core.doc_generator import draft_complaint

st.set_page_config(page_title="Rights Navigator", page_icon="⚖️")

st.title("⚖️ Rights Navigator")
st.caption("Describe your tenant, consumer, or workplace dispute — get a grounded, step-by-step path forward.")

default_problem = st.session_state.pop("rn_prefill", "My landlord has not returned my security deposit.")

with st.container(border=True):
    problem = st.text_input("Your problem", value=default_problem)
    analyze_clicked = st.button("Analyze", type="primary", use_container_width=True)

if analyze_clicked and problem.strip():
    with st.spinner("Understanding your problem..."):
        try:
            st.session_state.rn_classification = classify(problem)
            plan, passages = get_action_plan(problem)

            if plan.get("grounded"):
                st.session_state.rn_mode = "grounded"
                st.session_state.rn_plan = plan
                st.session_state.rn_passages = passages
            else:
                st.session_state.rn_mode = "general"
                st.session_state.rn_general = get_general_guidance(problem)

            st.session_state.rn_problem = problem
        except Exception as e:
            st.error(f"Something went wrong: {e}")

if st.session_state.get("rn_mode") == "grounded":
    classification = st.session_state.rn_classification
    plan = st.session_state.rn_plan
    passages = st.session_state.rn_passages

    st.divider()
    st.success("✅ Grounded in official documents in our database")

    with st.container(border=True):
        st.subheader("Understanding")
        col1, col2 = st.columns([2, 1])
        with col1:
            st.caption("Issue")
            st.markdown(f"**{classification.get('issue_short', '—')}**")
        with col2:
            st.caption("Location")
            st.badge(classification.get("location", "—"), color="blue")
        st.divider()
        st.write(plan.get("summary", ""))

    with st.container(border=True):
        st.subheader("Your Possible Options")
        for r in plan.get("rights", []):
            st.markdown(f"- ✅ {r}")

    with st.container(border=True):
        st.subheader("Documents You May Need")
        for d in plan.get("documents", []):
            st.checkbox(d)

    with st.container(border=True):
        st.subheader("Authority to Approach")
        st.write(plan.get("authority", "Not specified"))
        st.subheader("Your Action Plan")
        for i, step in enumerate(plan.get("action_plan", []), 1):
            st.markdown(f"{i}. {step}")

    if plan.get("warnings"):
        with st.container(border=True):
            st.subheader("⚠ Please Note")
            for w in plan["warnings"]:
                st.warning(w)

    with st.expander("📄 Sources"):
        for p in passages:
            st.caption(f"{p['source']} — {p['reference']}")

    st.divider()
    if st.button("Generate Complaint", use_container_width=True):
        with st.spinner("Drafting..."):
            complaint = draft_complaint(st.session_state.rn_problem, plan.get("authority", ""), plan.get("action_plan", []))
            st.text_area("Draft Complaint", value=complaint, height=300)

    st.caption("⚠️ This is civic guidance, not a substitute for professional legal advice.")

elif st.session_state.get("rn_mode") == "general":
    g = st.session_state.rn_general

    st.divider()
    st.warning("ℹ️ No specific official document on this yet — general legal information")

    with st.container(border=True):
        st.write(g.get("summary", ""))
        st.subheader("General Guidance")
        for point in g.get("general_guidance", []):
            st.markdown(f"- {point}")
        st.subheader("Suggested Next Steps")
        for i, step in enumerate(g.get("suggested_next_steps", []), 1):
            st.markdown(f"{i}. {step}")

    st.caption(f"⚠️ {g.get('disclaimer', 'This is general information, not verified legal advice. Consult a lawyer or your District Legal Services Authority.')}")