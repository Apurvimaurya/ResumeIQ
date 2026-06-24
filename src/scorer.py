from src.preprocessing import preprocess
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match_score(resume_text, jd_text):

    # preprocess
    resume_text = preprocess(resume_text)
    jd_text = preprocess(jd_text)

    # vectorize
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])

    # separate vectors
    resume_vector = tfidf_matrix[0]
    jd_vector = tfidf_matrix[1]

    # cosine similarity
    similarity = cosine_similarity(resume_vector, jd_vector)

    # percentage score
    score = similarity[0][0] * 100

    return round(score, 2)