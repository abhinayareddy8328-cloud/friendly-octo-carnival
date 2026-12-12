import streamlit as st

st.set_page_config(page_title="HireMind AI", page_icon="🧠", layout="wide")

st.title("🧠 HireMind AI — Smart Candidate Screening & Evaluation")
st.caption("Automated Resume Matching, Skill Gap Analysis & Interview Rubric Generator")

with st.sidebar:
    st.header("Job Configuration")
    role_title = st.text_input("Target Role", value="Embedded & AI Software Engineer")
    min_exp = st.slider("Minimum Experience (Years)", 0, 10, 2)
    must_have_skills = st.text_area(
        "Required Skills (comma-separated)",
        value="Python, Machine Learning, Streamlit, REST APIs, Git",
    )

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Job Description")
    jd_text = st.text_area(
        "Paste Job Description",
        height=200,
        value="Looking for an engineer skilled in Python, Machine Learning, Streamlit, and REST APIs to build AI-powered workflows.",
    )

with col2:
    st.subheader("2. Candidate Resume")
    resume_text = st.text_area(
        "Paste Candidate Resume",
        height=200,
        value="B.E. Electronics & Communication graduate with 2 years of experience building Python data pipelines, Streamlit dashboards, and ML models.",
    )

if st.button("Evaluate Candidate", type="primary"):
    req_list = [s.strip().lower() for s in must_have_skills.split(",") if s.strip()]
    resume_lower = resume_text.lower()
    matched = [s for s in req_list if s in resume_lower]
    missing = [s for s in req_list if s not in resume_lower]
    score = int((len(matched) / max(len(req_list), 1)) * 100)

    st.divider()
    m1, m2, m3 = st.columns(3)
    m1.metric("Overall Match Score", f"{score}%")
    m2.metric("Matched Skills", f"{len(matched)} / {len(req_list)}")
    m3.metric("Recommendation", "Shortlist" if score >= 60 else "Review")

    st.success(f"**Matched Skills:** {', '.join(matched) if matched else 'None'}")
    if missing:
        st.warning(f"**Skill Gaps to Probe in Interview:** {', '.join(missing)}")
