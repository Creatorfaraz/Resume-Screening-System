class Job:
    #Represents a job opening with specific requirements.
    def __init__(self, title: str, required_skills: set, min_experience: float, education_level: str):
        self.title = title
        self.required_skills = set(skill.lower() for skill in required_skills)
        self.min_experience = min_experience
        self.education_level = education_level

class Candidate:
    #Represents a job applicant with encapsulated data.
    def __init__(self, name: str, skills: list, experience: float, education: str):
        # Private attributes for encapsulation
        self.__name = name
        self.__skills = set(skill.lower().strip() for skill in skills)
        self.__experience = float(experience)
        self.__education = education
        self.__score = 0.0 
        
    # Getters to securely access data
    def get_name(self) -> str:
        return self.__name
    def get_skills(self) -> set:
        return self.__skills
    def get_experience(self) -> float:
        return self.__experience
    def get_education(self) -> str:
        return self.__education   
    def set_score(self, score: float):
        self.__score = score   
    def get_score(self) -> float:
        return self.__score