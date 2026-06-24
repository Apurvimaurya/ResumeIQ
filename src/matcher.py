from src.preprocessing import preprocess
TECH_SKILLS = { #set because of fast lookup
    "python",
    "java",
    "c++",
    "sql",
    "mysql",
    "pandas",
    "numpy",
    "tensorflow",
    "pytorch",
    "machine learning",
    "deep learning",
    "nlp",
    "docker",
    "kubernetes",
    "spring boot",
    "rest api",
    "javascript",
    "nodejs",
    "reactjs",
    "scikit learn",
    "openCV",
    "xgboost",
    "keras",
    "flask",
    "django",
    "fastapi",
    "php",
    "spring",
    "html",
    "css",
    "react",
    "angular",
    "aws", 
    "azure",
    "linux",
    "wireshark",
    "metasploit"
}
def extract_skills(text):
    clean_text= preprocess(text)
    s= set()
    for skill in TECH_SKILLS:
        if skill in clean_text:
            s.add(skill)
    return s
def compare_skills(resume_text, jd_text):
    resume_skills= extract_skills(resume_text)
    jd_skills= extract_skills(jd_text)
    matched= resume_skills.intersection(jd_skills)
    missing= jd_skills- resume_skills
    print("Matched Skills:",matched)
    print("Missing Skills: " , missing)
    total_skills= len(matched)+ len(missing)
    if total_skills==0:
        return 0
    skill_score= (len(matched)/ total_skills)*100
    skill_score= round(skill_score,2)
    return skill_score, matched, missing

def final_score(skill_score, similarity_score):
    similarity_weight = 0.5
    skill_weight = 0.5
    score= similarity_score * similarity_weight+ skill_score * skill_weight
    return round(score,2)
    