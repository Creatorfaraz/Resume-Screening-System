import sys
from models import Job
from resume_parser import ResumeParser
from calculator import ScoreCalculator
from system import ScreeningSystem

def main():
    print("\n" + "="*50)
    print("🚀 TERMINAL RESUME SCREENING SYSTEM")
    print("="*50)

    try:
        title = input("Enter Job Title: ").strip()
        if not title:
            print("Error: Job title cannot be empty.")
            sys.exit(1)

        raw_skills = input("Enter required skills (comma-separated): ")
        # Data cleaning at the point of entry
        required_skills = {skill.strip().lower() for skill in raw_skills.split(',')}

        min_exp = float(input("Enter minimum years of experience : "))
        edu_level = input("Enter required minimum education : ").strip().capitalize()
        
    except ValueError:
        print("\n[!] Invalid input detected. Experience must be a number. System exiting.")
        sys.exit(1)

    target_job = Job(
        title=title, 
        required_skills=required_skills, 
        min_experience=min_exp, 
        education_level=edu_level
    )
    weights = {'skills': 0.5, 'experience': 0.3, 'education': 0.2}
    print("\n[System] Initializing Parser and Math Engine...")
    
    try:
        parser = ResumeParser("data/resumes.csv")
        calculator = ScoreCalculator(weights)
        system = ScreeningSystem(target_job, parser, calculator)
    except FileNotFoundError:
        print("\n[!] CRITICAL: data/resumes.csv not found. Ensure your data folder exists.")
        sys.exit(1)

    print(f"[System] Screening candidates for {title}...")
    top_candidates = system.run_screening(top_n=5)

    top_candidates['Match Score'] = top_candidates['Match Score'].astype(str) + '%'

    print("\n" + "="*50)
    print(f"🏆 TOP 5 CANDIDATES FOR: {title.upper()}")
    print("="*50)
    print(top_candidates.to_string(index=False))
    #Export to CSV
    export_filename = "shortlisted_candidates.csv"
    top_candidates.to_csv(export_filename, index=False)
    print("\n" + "="*50)
    print(f"✅ SUCCESS: Top candidates exported to '{export_filename}' for HR review.")
    print("="*50 + "\n")
if __name__ == "__main__":
    main()