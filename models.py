VALID_SKILLS = [
    "Python", "Java", "C++", "JavaScript", "HTML/CSS",
    "SQL", "React", "Node.js", "Flutter", "Machine Learning",
    "Data Science", "Cybersecurity", "Cloud Computing", "Git/GitHub",
    "UI/UX Design"
]

VALID_INTERESTS = [
    "Web Development", "Mobile Apps", "AI/ML", "Game Development",
    "IoT", "Blockchain", "Data Analytics", "Cybersecurity",
    "Cloud Solutions", "Open Source"
]

VALID_ROLES = [
    "Frontend Developer", "Backend Developer", "Full Stack Developer",
    "UI/UX Designer", "Data Analyst", "ML Engineer", "DevOps",
    "Project Manager", "Presenter", "Researcher"
]

EXPERIENCE_LEVELS = {
    1: "Beginner",
    2: "Intermediate",
    3: "Advanced",
    4: "Expert"
}

WORK_PREFERENCES = ["Remote", "In-Person", "Hybrid"]

ESSENTIAL_ROLES = {"Frontend Developer", "Backend Developer", "UI/UX Designer", "Presenter"}


def create_participant_profile(name, skills, interests, experience_level,
                               preferred_roles, work_preference, quiz_scores):
    return {
        "name": name,
        "skills": skills,
        "interests": interests,
        "experience_level": experience_level,
        "preferred_roles": preferred_roles,
        "work_preference": work_preference,
        "quiz_scores": quiz_scores,
    }


def validate_participant_data(participant):
    if not isinstance(participant, dict):
        return (False, "Participant data must be a dictionary.")

    required_keys = (
        "name", "skills", "interests", "experience_level",
        "preferred_roles", "work_preference", "quiz_scores"
    )
    for key in required_keys:
        if key not in participant:
            return (False, f"Missing required field: '{key}'")

    if not isinstance(participant["name"], str) or not participant["name"].strip():
        return (False, "Name must be a non-empty string.")

    for field in ("skills", "interests", "preferred_roles"):
        if not isinstance(participant[field], list) or not participant[field]:
            return (False, f"{field.replace('_', ' ').capitalize()} must be a non-empty list.")

    for skill in participant["skills"]:
        if skill not in VALID_SKILLS:
            return (False, f"Invalid skill: '{skill}'")

    exp = participant["experience_level"]
    if isinstance(exp, bool) or exp not in EXPERIENCE_LEVELS:
        return (False, "Experience level must be 1, 2, 3, or 4.")

    if participant["work_preference"] not in WORK_PREFERENCES:
        return (False, f"Work preference must be one of: {WORK_PREFERENCES}")

    quiz = participant["quiz_scores"]
    if not isinstance(quiz, dict):
        return (False, "Quiz scores must be a dictionary.")

    for trait in ("communication", "problem_solving", "leadership", "work_habits", "collaboration"):
        if trait not in quiz:
            return (False, f"Missing quiz score for trait: '{trait}'")
        score = quiz[trait]
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            return (False, f"Quiz score for '{trait}' must be a number.")
        if not (0.0 <= score <= 1.0):
            return (False, f"Quiz score for '{trait}' must be between 0.0 and 1.0.")

    return (True, "")
