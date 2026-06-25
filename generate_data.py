import pandas as pd
import numpy as np
import random

# Generating dummy data
names = [f"Candidate_{i}" for i in range(1, 51)]
skills_pool = ["python, pandas", "java, c++", "python, sql, numpy", "html, css", "aws, docker", np.nan]
education_pool = ["Bachelor", "Master", "PhD", np.nan]

data = {pytho
    "Name": names,
    "Skills": [random.choice(skills_pool) for _ in range(50)],
    "Experience": [np.random.choice([1.0, 3.5, 5.0, 8.0, np.nan]) for _ in range(50)],
    "Education": [random.choice(education_pool) for _ in range(50)]
}

# Create a DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("data/resumes.csv", index=False)
print("resumes.csv generated successfully! 📄")