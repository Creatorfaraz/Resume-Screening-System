import pandas as pd
from models import Candidate 

class ResumeParser:
    #Handles loading, cleaning, and parsing raw resume data.
    
    def __init__(self, file_path: str):
        self.file_path = file_path

    def parse_resumes(self) -> list:
        #Reads the CSV, cleans missing data, and returns Candidate objects.
        # Load the data
        df = pd.read_csv(self.file_path)
        
        # Clean the data
        # Fill missing experience with 0.0
        df['Experience'] = df['Experience'].fillna(0.0)
        # Drop rows where Name or Skills are missing
        df = df.dropna(subset=['Name', 'Skills'])
        
        candidates = []
        
        #Iterate and create objects
        for index, row in df.iterrows():
            name = row['Name']
            skills = row['Skills'].split(',') 
            experience = row['Experience']
            education = row['Education']
            
            candidate = Candidate(name, skills, experience, education)
            candidates.append(candidate)
            
        return candidates