# AI-Powered Resume Screening Tool
This is my project for the **AI Automation Internship at HZ Software Solutions**. The goal was to build a tool that helps HR teams skip the manual work of reading every single resume and focus on the candidates that actually match the job requirements.
##  What it does
- **Reads Files:** It can handle both PDF and Word documents (the most common resume formats).
- **Smart Analysis:** It doesn't just look for keywords; it uses **TF-IDF Vectorization** to understand the context of the Job Description and compares it with the candidate's resume.
- **Visual Ranking:** It ranks everyone from best to least match and shows a quick bar chart for easy comparisons.
## Tech I Used
- **Streamlit:** For building the dashboard quickly.
- **Scikit-Learn:** For the Cosine Similarity logic.
- **PyPDF2 & python-docx:** For parsing the raw files.
- **Pandas:** To organize the results into a neat table.

## How to run it
1. First, install the requirements:
   pip install streamlit PyPDF2 python-docx pandas scikit-learn

## Then, run the app:
2. streamlit run app.py