import unittest
from models import Job, Candidate
from calculator import ScoreCalculator

class TestScoringEngine(unittest.TestCase):
    def setUp(self):
        #This runs before every single test. It sets up our baseline job.
        self.job = Job(
            title="Data Scientist", 
            required_skills={"python", "sql", "numpy", "pandas"}, 
            min_experience=3.0, 
            education_level="Master"
        )
        self.weights = {'skills': 0.5, 'experience': 0.3, 'education': 0.2}
        self.calculator = ScoreCalculator(self.weights)

    def test_perfect_candidate_score(self):
        """Test if a flawless candidate gets a 100% score."""
        # 4/4 skills, 10 years exp, PhD
        perfect = Candidate("Perfect Pete", ["python", "sql", "numpy", "pandas"], 10.0, "PhD")  
        self.calculator.calculate_scores([perfect], self.job)
        # Assert that the score is exactly 100.0
        self.assertEqual(perfect.get_score(), 100.0, "Math failed: Perfect candidate did not score 100.")
    def test_partial_candidate_score(self):
        # Math: Skills 2/4 (0.25) + Exp 5/10 (0.15) + Edu Bachelor 1/3 (0.0667) = 0.4667 * 100 = 46.67
        average = Candidate("Average Andy", ["python", "sql", "html"], 5.0, "Bachelor")
        
        self.calculator.calculate_scores([average], self.job)
        
        # We use AlmostEqual because of floating-point rounding at the 2nd decimal place
        self.assertAlmostEqual(average.get_score(), 46.67, places=2, msg="Math failed: Partial calculation is incorrect.")

    def test_zero_match_score(self):
        """Test if a completely irrelevant candidate gets a 0% score."""
        zero = Candidate("Clueless Carl", ["cooking", "cleaning"], 0.0, "None")
        
        self.calculator.calculate_scores([zero], self.job)
        
        self.assertEqual(zero.get_score(), 0.0, "Math failed: Zero candidate received points.")

if __name__ == "__main__":
    unittest.main()