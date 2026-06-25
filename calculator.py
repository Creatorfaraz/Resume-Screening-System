import numpy as np
class ScoreCalculator:
    #Calculates candidate scores efficiently using NumPy.
    def __init__(self, weights: dict):
        self.weights = weights
        # Map text education levels to numerical tiers
        self.edu_map = {"Bachelor": 1.0, "Master": 2.0, "PhD": 3.0}

    def calculate_scores(self, candidates: list, job) -> list:
        skills_scores = []
        exp_scores = []
        edu_scores = []
        
        # Extract raw data
        for c in candidates:
            # Skills match
            matched = c.get_skills().intersection(job.required_skills)
            skills_scores.append(len(matched) / max(len(job.required_skills), 1))
            
            # Experience and Education
            exp_scores.append(c.get_experience())
            edu_scores.append(self.edu_map.get(str(c.get_education()), 0.0))
            
        # Convert to NumPy arrays
        skills_array = np.array(skills_scores)
        exp_array = np.array(exp_scores)
        edu_array = np.array(edu_scores)
        
        # Normalize arrays to a 0.0 - 1.0 scale
        # Cap experience at 10 years for scoring purposes
        exp_array = np.clip(exp_array / 10.0, 0, 1) 
        # Max education score is 3.0 (PhD)
        edu_array = edu_array / 3.0 
        
        # Apply scalar multiplication (Weights)
        weighted_skills = skills_array * self.weights.get('skills', 0.5)
        weighted_exp = exp_array * self.weights.get('experience', 0.3)
        weighted_edu = edu_array * self.weights.get('education', 0.2)
        
        #Combine the scores using simple addition
        total_scores = weighted_skills + weighted_exp + weighted_edu
        
        # Assign the final score back to each candidate object
        for i, candidate in enumerate(candidates):
            # We round to 2 decimal places to make the output look clean
            candidate.set_score(round(total_scores[i] * 100, 2))   
        return candidates