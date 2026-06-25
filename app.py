import streamlit as st
import pandas as pd
from models import Job
from resume_parser import ResumeParser
from calculator import ScoreCalculator
from system import ScreeningSystem

# Set the page configuration for the browser tab
st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")

st.title("Resume Screening System")
st.markdown("Enter the job requirements below to instantly rank candidates based on skills, experience, and education.")

# 1. UI Layout: We use columns to make the input form look clean
col1, col2 = st.columns(2)

with col1:
    st.subheader("Job Details")
    title = st.text_input("Job Title", value="Data Scientist")
    raw_skills = st.text_input("Required Skills (comma-separated)", value="python, pandas, numpy, sql")

with col2:
    st.subheader("Minimum Requirements")
    min_exp = st.number_input("Minimum Years of Experience", min_value=0.0, max_value=20.0, value=3.0, step=0.5)
    edu_level = st.selectbox("Minimum Education Required", options=["Bachelor", "Master", "PhD"])

# 2. Trigger the engine
if st.button("🔍 Run Screening", type="primary"):
    
    # We use st.spinner to show the user the system is thinking
    with st.spinner("Analyzing candidates..."):
        
        # Clean inputs
        required_skills = {skill.strip().lower() for skill in raw_skills.split(',')}
        
        # Instantiate the Job
        target_job = Job(title, required_skills, min_exp, edu_level)
        weights = {'skills': 0.5, 'experience': 0.3, 'education': 0.2}
        
        try:
            # Initialize backend components
            parser = ResumeParser("data/resumes.csv")
            calculator = ScoreCalculator(weights)
            system = ScreeningSystem(target_job, parser, calculator)
            
            # Run the pipeline
            top_candidates = system.run_screening(top_n=10)
            
            # Format scores as percentages
            top_candidates['Match Score'] = top_candidates['Match Score'].astype(str) + '%'
            
            st.success(f"Successfully screened candidates for {title}!")
            
            # 3. Display the DataFrame beautifully on the web page
            st.subheader(f"Top Ranked Candidates")
            st.dataframe(top_candidates, use_container_width=True)
            
            # 4. Streamlit Download Button for HR
            csv_export = top_candidates.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Shortlist as CSV",
                data=csv_export,
                file_name=f"shortlisted_{title.replace(' ', '_').lower()}.csv",
                mime="text/csv",
            )
            
        except FileNotFoundError:
            st.error("CRITICAL ERROR: 'data/resumes.csv' not found. Check your file structure.")
