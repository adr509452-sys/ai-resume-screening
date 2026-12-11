
"""Extract technical skills from resume text."""

import re


SKILLS_DATABASE = [
    "Python",
    "Java",
    "JavaScript",
    "C",
    "C++",
    "C#",
    "SQL",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Django",
    "Flask",
    "Machine Learning",
    "Deep Learning",
    "Data Science",
    "Artificial Intelligence",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Git",
    "Linux",
    "Docker",
    "AWS",
    "Communication",
    "Problem Solving",
    "Teamwork",
    "Management",
]


def extract_skills(text):
    """Find matching skills in resume text."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        return []

    found_skills = []

    for skill in SKILLS_DATABASE:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
