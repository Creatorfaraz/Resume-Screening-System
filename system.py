import pandas as pd

class ScreeningSystem:
    #Orchestrates the resume screening process.
    
    def __init__(self, job, parser, calculator):
        self.job = job
        self.parser = parser
        self.calculator = calculator

    def run_screening(self, top_n: int = 5) -> pd.DataFrame:
        #Parse the resumes
        candidates = self.parser.parse_resumes()
        
        #Calculate scores
        scored_candidates = self.calculator.calculate_scores(candidates, self.job)
        
        #Extract final data into a format Pandas can use
        results = []
        for c in scored_candidates:
            results.append({
                'Name': c.get_name(),
                'Match Score': c.get_score(),
                'Education': c.get_education(),
                'Experience (Yrs)': c.get_experience()
            })
        #Create DataFrame and sort
        df_results = pd.DataFrame(results)
        df_sorted = df_results.sort_values(by='Match Score', ascending=False)
        return df_sorted.head(top_n)