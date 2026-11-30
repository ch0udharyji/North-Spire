from storage import save_participants

SAMPLE_PARTICIPANTS = [
    {
        "name": "Aditi Sharma",
        "skills": ["Python", "SQL", "Machine Learning", "Git/GitHub"],
        "interests": ["AI/ML", "Data Analytics"],
        "experience_level": 3,
        "preferred_roles": ["ML Engineer", "Data Analyst"],
        "work_preference": "Hybrid",
        "quiz_scores": {
            "communication": 0.85,
            "problem_solving": 0.90,
            "leadership": 0.80,
            "work_habits": 0.85,
            "collaboration": 0.90
        }
    },
    {
        "name": "Shubham Choudhary",
        "skills": ["Python", "Java", "Node.js", "SQL"],
        "interests": ["Web Development", "Cloud Solutions"],
        "experience_level": 3,
        "preferred_roles": ["Backend Developer", "DevOps"],
        "work_preference": "Hybrid",
        "quiz_scores": {
            "communication": 0.80,
            "problem_solving": 0.85,
            "leadership": 0.75,
            "work_habits": 0.80,
            "collaboration": 0.85
        }
    },
    {
        "name": "Ayman Khan",
        "skills": ["JavaScript", "React", "HTML/CSS", "UI/UX Design"],
        "interests": ["Web Development", "Mobile Apps"],
        "experience_level": 2,
        "preferred_roles": ["Frontend Developer", "UI/UX Designer"],
        "work_preference": "In-Person",
        "quiz_scores": {
            "communication": 0.90,
            "problem_solving": 0.70,
            "leadership": 0.60,
            "work_habits": 0.75,
            "collaboration": 0.95
        }
    },
    {
        "name": "Sargam Singh",
        "skills": ["Python", "Flutter", "Git/GitHub", "Data Science"],
        "interests": ["Mobile Apps", "Open Source"],
        "experience_level": 2,
        "preferred_roles": ["Full Stack Developer", "Presenter"],
        "work_preference": "In-Person",
        "quiz_scores": {
            "communication": 0.85,
            "problem_solving": 0.75,
            "leadership": 0.65,
            "work_habits": 0.80,
            "collaboration": 0.80
        }
    },
    {
        "name": "Janya Suri",
        "skills": ["C++", "Java", "Cybersecurity", "SQL"],
        "interests": ["Cybersecurity", "IoT"],
        "experience_level": 4,
        "preferred_roles": ["Backend Developer", "Project Manager"],
        "work_preference": "Remote",
        "quiz_scores": {
            "communication": 0.75,
            "problem_solving": 0.95,
            "leadership": 0.90,
            "work_habits": 0.85,
            "collaboration": 0.70
        }
    },
    {
        "name": "Rohan Gupta",
        "skills": ["JavaScript", "HTML/CSS", "UI/UX Design", "React"],
        "interests": ["Web Development", "Game Development"],
        "experience_level": 1,
        "preferred_roles": ["Frontend Developer", "UI/UX Designer"],
        "work_preference": "Hybrid",
        "quiz_scores": {
            "communication": 0.70,
            "problem_solving": 0.60,
            "leadership": 0.40,
            "work_habits": 0.65,
            "collaboration": 0.80
        }
    },
    {
        "name": "Priya Verma",
        "skills": ["Machine Learning", "Python", "Data Science", "SQL"],
        "interests": ["AI/ML", "Data Analytics"],
        "experience_level": 3,
        "preferred_roles": ["ML Engineer", "Presenter"],
        "work_preference": "Remote",
        "quiz_scores": {
            "communication": 0.90,
            "problem_solving": 0.80,
            "leadership": 0.70,
            "work_habits": 0.75,
            "collaboration": 0.85
        }
    },
    {
        "name": "Kabir Mehta",
        "skills": ["Node.js", "Cloud Computing", "Git/GitHub", "SQL"],
        "interests": ["Cloud Solutions", "Blockchain"],
        "experience_level": 3,
        "preferred_roles": ["Backend Developer", "DevOps"],
        "work_preference": "In-Person",
        "quiz_scores": {
            "communication": 0.65,
            "problem_solving": 0.85,
            "leadership": 0.50,
            "work_habits": 0.90,
            "collaboration": 0.75
        }
    },
    {
        "name": "Ananya Desai",
        "skills": ["Flutter", "UI/UX Design", "HTML/CSS", "JavaScript"],
        "interests": ["Mobile Apps", "Web Development"],
        "experience_level": 2,
        "preferred_roles": ["UI/UX Designer", "Frontend Developer"],
        "work_preference": "Hybrid",
        "quiz_scores": {
            "communication": 0.80,
            "problem_solving": 0.70,
            "leadership": 0.55,
            "work_habits": 0.70,
            "collaboration": 0.90
        }
    },
    {
        "name": "Vikram Malhotra",
        "skills": ["Python", "C++", "Cybersecurity", "Cloud Computing"],
        "interests": ["Cybersecurity", "Cloud Solutions"],
        "experience_level": 4,
        "preferred_roles": ["Project Manager", "Backend Developer"],
        "work_preference": "Hybrid",
        "quiz_scores": {
            "communication": 0.85,
            "problem_solving": 0.90,
            "leadership": 0.85,
            "work_habits": 0.90,
            "collaboration": 0.80
        }
    }
]

if __name__ == "__main__":
    print("🌱 Seeding realistic test data into NorthSpire...")
    save_participants(SAMPLE_PARTICIPANTS)
    print("✅ Seed completed! Run 'python main.py' to explore.")
