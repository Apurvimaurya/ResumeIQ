import streamlit as st
from src.parser import extract_text_from_pdf
from src.scorer import calculate_match_score
from src.matcher import compare_skills, final_score

st.title("**RESUME_IQ**")
st.write("AI-Powered Resume Screening Using NLP")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

jd_text= st.text_area("Paste Job Description" , height=250)

if(st.button("Analyze Resume")):
    if uploaded_file is None:
        st.error("Please upload a resume PDF!")
        st.stop()

    if not jd_text.strip():
        st.error("Please paste a job description!")
        st.stop()

    resume_text= extract_text_from_pdf(uploaded_file)
    similarity_score = calculate_match_score(resume_text,jd_text)
    skill_score, matched, missing = compare_skills(resume_text,jd_text)
    final= final_score(skill_score, similarity_score)
    st.metric("Match Score:", f"{final}%")
    st.progress(final/100)
    col1, col2= st.columns(2)
    with col1: 
        st.subheader("✅Matched Skills: ")
        matched_html = ""
        for skill in matched:
            matched_html+=f"""
            <span style="
            background-color:#00008b ;
            color: white;
            padding:6px 12px;
            border-radius:12px;
            margin:4px;
            display:inline-block;
            ">
            {skill}
            </span>
            """
        st.markdown(matched_html,unsafe_allow_html=True)
    with col2:
        st.subheader("❌ Missing Skills")
        for skill in missing:
            st.error(skill)
        
    if final >= 70:
            st.success("Strong match")
    elif final >= 40:
            st.warning("Moderate match")
    else:
            st.error("Low match")
        
    


st.divider()
st.caption("Built with Python • Streamlit • Scikit-learn")