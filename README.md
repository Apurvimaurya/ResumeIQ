# ResumeIQ — NLP-Based Resume Screening System


🚀 **Live Demo:** [Try ResumeIQ Here](https://resumeiq-hpnfrtybn5ksrgkxgvcevw.streamlit.app/)

ResumeIQ is an end-to-end NLP-powered resume screening system that analyzes how well a candidate’s resume matches a given job description.

The system combines semantic text similarity and rule-based skill extraction to generate an explainable match score, helping recruiters or applicants quickly evaluate candidate-job fit.

---

## Features

* Upload resume as PDF
* Extract text from resume using PDF parsing
* Paste job description manually
* NLP preprocessing of resume and job description text
* Semantic similarity scoring using TF-IDF + Cosine Similarity
* Skill extraction from resumes and job descriptions
* Match score calculation using hybrid scoring
* Display matched and missing skills
* Simple interactive frontend using Streamlit

---

## Problem Statement

Recruiters often receive hundreds of resumes for a single role. Manual screening is time-consuming and inconsistent.

ResumeIQ automates the initial screening process by comparing resumes with job descriptions and generating an interpretable compatibility score.

This helps:

* Recruiters shortlist candidates faster
* Applicants identify missing skills
* Improve transparency in ATS-style screening

---

## ML / NLP Pipeline

ResumeIQ follows the pipeline below:

Resume PDF
->
PDF Parsing
->
Text Preprocessing
->
TF-IDF Vectorization
↓
Cosine Similarity Calculation
->
Skill Extraction
->
Hybrid Score Calculation
->
Final Match Score

---

## Tech Stack

### Languages

* Python

### Libraries

* scikit-learn
* Streamlit
* NumPy
* Pandas
* PyPDF2
* nltk

### NLP Concepts Used

* Text preprocessing
* TF-IDF vectorization
* Cosine similarity
* Rule-based skill extraction
* Hybrid scoring

---

## Scoring Logic

The final score combines multiple signals instead of relying on a single metric.

### 1. Semantic Similarity

Measures overall textual similarity between resume and job description.

Used:

* TF-IDF Vectorizer
* Cosine Similarity

### 2. Skill Match Score

Extracts technical skills and compares overlap.

Example:
Matched Skills:

* Python
* SQL
* TensorFlow

Missing Skills:

* Docker
* AWS

### Final Hybrid Score

Final Score = 0.5 × Semantic Similarity + 0.5 × Skill Match Score

This hybrid approach improves ranking quality compared to using only similarity.

---

## Project Structure

```bash
ResumeIQ/
│
├── data/
│   └── sample_data/
│
├── notebooks/
│   └── experiments.ipynb
│
├── src/
│   ├── parser.py
│   ├── preprocessing.py
│   ├── scorer.py
│   └── skill_matcher.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd ResumeIQ
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

---

## Example Output

Match Score: 78.4%

Matched Skills:

* Python
* SQL
* TensorFlow

Missing Skills:

* Docker
* Kubernetes

Interpretation:
Strong Match

---

## Key Learnings

Through this project, I learned:

* Building an end-to-end NLP pipeline
* Converting text into numerical representations
* Measuring semantic similarity
* Feature engineering using multiple signals
* Hybrid scoring for better predictions
* Building deployable ML applications with Streamlit

---

## Limitations

Current limitations include:

* Skill extraction relies on predefined skill dictionary
* Exact skill matching only (no synonym handling)
* Cannot parse image-based/scanned PDFs
* TF-IDF has limited semantic understanding

---

## Future Improvements

Planned improvements:

* BERT/Sentence Transformers embeddings
* Fuzzy matching for skill aliases
* Weighted priority keywords from JDs
* Job recommendation system using external APIs
* OCR support for scanned resumes

---

## Author

Built as part of my AI/ML learning journey while exploring NLP and applied machine learning.
