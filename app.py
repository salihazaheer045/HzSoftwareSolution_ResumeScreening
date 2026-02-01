import streamlit as st
import PyPDF2
import docx
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page configuration for the Dashboard 
st.set_page_config(page_title="HZ AI Resume Screener", layout="wide")

def extract_text(file):
    text = ""
    try:
        # Core Requirement: Extract text using NLP/Python libraries 
        if file.name.endswith('.pdf'):
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() or ""
        elif file.name.endswith('.docx'):
            doc = docx.Document(file)
            for para in doc.paragraphs:
                text += para.text + "\n"
    except Exception as e:
        st.error(f"Error reading {file.name}: {e}")
    return text

# UI Header
st.title(" AI Resume Screening & Candidate Ranking System")
st.markdown("---")

# Main Layout
col1, col2 = st.columns([1, 2])

with col1:
    st.header("Job Settings")
    # Core Requirement: Analyze job descriptions
    jd_text = st.text_area("Paste Job Description (JD) here:", height=300)

    # Core Requirement: Upload resumes (PDF/DOCX format) 
    uploaded_files = st.file_uploader("Upload Resumes (PDF/DOCX)", type=['pdf', 'docx'], accept_multiple_files=True)

with col2:
    # Core Requirement: Display results on an admin dashboard 
    st.header("Admin Dashboard: Candidate Rankings")
    
    if st.button("Start AI Screening") and jd_text and uploaded_files:
        results = []
        
        for file in uploaded_files:
            # Step: Extract skills, experience, and keywords using NLP 
            resume_content = extract_text(file)
            
            if resume_content.strip():
                # AI Logic: Using TF-IDF and Cosine Similarity for Ranking 
                corpus = [jd_text, resume_content]
                vectorizer = TfidfVectorizer(stop_words='english')
                tfidf_matrix = vectorizer.fit_transform(corpus)
                
                # Calculate Match Percentage based on relevance 
                match_percentage = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0] * 100
                
                results.append({
                    "Candidate Name": file.name,
                    "Match Score": round(match_percentage, 2)
                })
        
        if results:
            # Core Requirement: Rank candidates based on relevance and skill match 
            df = pd.DataFrame(results).sort_values(by="Match Score", ascending=False)
            
            # Displaying Results on Dashboard 
            st.success("Screening Complete!") 
            st.table(df)
            
            # Feature for visualization
            st.bar_chart(df.set_index("Candidate Name"))
        else:
            st.warning("No text could be extracted from the uploaded files.")
    else:
        st.info("Please provide a Job Description and upload at least one Resume to begin.")

# Footer as per company requirement 
st.markdown("---")
st.caption("Developed By Saliha for HZSoftwareSolutions AI Automation Internship")