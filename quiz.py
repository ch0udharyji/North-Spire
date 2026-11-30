from ui_utils import clear_screen, print_screen_header

QUIZ_QUESTIONS = [
    {
        "question": "How do you prefer to communicate with your teammates?",
        "trait": "communication",
        "options": {
            "a": "Face-to-face or video calls — I like real-time conversation",
            "b": "Messaging apps (Slack, WhatsApp) — quick and flexible",
            "c": "Email or documents — I prefer organized, written communication",
            "d": "Shared boards (Trello, Notion) — visual and structured"
        },
        "scores": {"a": 0.9, "b": 0.7, "c": 0.5, "d": 0.6}
    },
    {
        "question": "When there's a disagreement in the team, how do you handle it?",
        "trait": "communication",
        "options": {
            "a": "I listen to everyone and try to find common ground",
            "b": "I present my view clearly and back it up with facts",
            "c": "I prefer to step back and let others resolve it",
            "d": "I suggest voting or using a structured decision process"
        },
        "scores": {"a": 0.9, "b": 0.7, "c": 0.3, "d": 0.6}
    },
    {
        "question": "When facing a complex bug or problem, what's your first approach?",
        "trait": "problem_solving",
        "options": {
            "a": "Break it down into smaller parts and solve step by step",
            "b": "Search online (Google, Stack Overflow) for similar solutions",
            "c": "Ask a teammate or mentor for guidance",
            "d": "Try different approaches quickly until something works"
        },
        "scores": {"a": 0.9, "b": 0.7, "c": 0.5, "d": 0.6}
    },
    {
        "question": "How do you handle tight deadlines?",
        "trait": "problem_solving",
        "options": {
            "a": "Plan ahead — I create a timeline and stick to it",
            "b": "Prioritize — I focus on the most important features first",
            "c": "Work under pressure — I do my best work with a deadline",
            "d": "Delegate — I split work among team members efficiently"
        },
        "scores": {"a": 0.8, "b": 0.9, "c": 0.6, "d": 0.7}
    },
    {
        "question": "In a team meeting, you usually...",
        "trait": "leadership",
        "options": {
            "a": "Take charge and set the agenda",
            "b": "Contribute ideas and support the discussion",
            "c": "Listen carefully and speak when I have something important",
            "d": "Mediate between different opinions to keep things moving"
        },
        "scores": {"a": 0.9, "b": 0.6, "c": 0.3, "d": 0.7}
    },
    {
        "question": "If the team is stuck on a decision, you tend to...",
        "trait": "leadership",
        "options": {
            "a": "Make a decision and take responsibility for it",
            "b": "Brainstorm new ideas to get unstuck",
            "c": "Suggest the team take a break and come back fresh",
            "d": "Research what other successful teams have done"
        },
        "scores": {"a": 0.9, "b": 0.7, "c": 0.4, "d": 0.6}
    },
    {
        "question": "What time of day are you most productive?",
        "trait": "work_habits",
        "options": {
            "a": "Early morning (6 AM – 10 AM)",
            "b": "Afternoon (12 PM – 5 PM)",
            "c": "Evening / Night (6 PM – 12 AM)",
            "d": "I'm flexible — I can work productively at any time"
        },
        "scores": {"a": 0.7, "b": 0.6, "c": 0.5, "d": 0.9}
    },
    {
        "question": "How do you organize your tasks during a project?",
        "trait": "work_habits",
        "options": {
            "a": "Detailed to-do lists with deadlines for each item",
            "b": "A rough plan — I adjust as I go",
            "c": "I work based on priority and deadlines",
            "d": "I go with the flow and handle things as they come"
        },
        "scores": {"a": 0.9, "b": 0.7, "c": 0.6, "d": 0.3}
    },
    {
        "question": "Do you prefer working alone or with others?",
        "trait": "collaboration",
        "options": {
            "a": "With a partner (pair programming / buddy system)",
            "b": "In a small group (3-4 people)",
            "c": "Alone on my own tasks, then merging with the team",
            "d": "Large group collaboration — the more minds, the better"
        },
        "scores": {"a": 0.7, "b": 0.8, "c": 0.5, "d": 0.9}
    },
    {
        "question": "How do you give feedback to teammates?",
        "trait": "collaboration",
        "options": {
            "a": "Directly and honestly — I believe in clear communication",
            "b": "Diplomatically — I focus on positives first, then suggestions",
            "c": "In writing (code reviews, comments) — I prefer structured feedback",
            "d": "Only when asked — I don't like to give unsolicited opinions"
        },
        "scores": {"a": 0.8, "b": 0.9, "c": 0.6, "d": 0.3}
    }
]


def run_quiz():
    trait_scores = {
        "communication": [],
        "problem_solving": [],
        "leadership": [],
        "work_habits": [],
        "collaboration": []
    }
    total_q = len(QUIZ_QUESTIONS)

    for i, q in enumerate(QUIZ_QUESTIONS, start=1):
        clear_screen()
        print_screen_header("🧩 NORTHSPIRE COMPATIBILITY QUIZ 🧩", f"Question {i} of {total_q}")

        pct = int((i / total_q) * 100)
        filled = int((i / total_q) * 20)
        bar = "█" * filled + "░" * (20 - filled)
        print(f"  Progress: [{bar}] {pct}% | Dimension: {q['trait'].replace('_', ' ').title()}\n")
        print(f"  {q['question']}\n")

        for letter, text in q["options"].items():
            print(f"    [{letter.upper()}] {text}")

        while True:
            answer = input("\n  Your choice (A/B/C/D): ").strip().lower()
            if answer in q["scores"]:
                break
            print("  ❌ Invalid choice! Please select A, B, C, or D.")

        trait_scores[q["trait"]].append(q["scores"][answer])

    return {
        trait: round(sum(scores) / len(scores), 2) if scores else 0.0
        for trait, scores in trait_scores.items()
    }


def display_quiz_results(scores):
    clear_screen()
    print_screen_header("📊 COMPATIBILITY ASSESSMENT RESULTS 📊", "Personality & Working Style Profile")

    trait_names = {
        "communication": "Communication Style",
        "problem_solving": "Problem Solving",
        "leadership": "Leadership Synergy",
        "work_habits": "Work Habits & Routine",
        "collaboration": "Collaboration Style"
    }

    for trait, score in scores.items():
        if score >= 0.75:
            level = "Strong  ⭐⭐⭐"
        elif score >= 0.45:
            level = "Balanced ⭐⭐"
        else:
            level = "Developing ⭐"

        display_name = trait_names.get(trait, trait.replace("_", " ").title())
        bar_len = int(score * 20)
        bar = "█" * bar_len + "░" * (20 - bar_len)
        print(f"  {display_name:.<26} {score:.2f}  [{bar}]  {level}")

    overall = sum(scores.values()) / len(scores) if scores else 0
    print("\n  " + "─" * 65)
    print(f"  {'Overall Trait Index':.<26} {overall:.2f}  (Normalized 0.0 - 1.0)")
    print("  " + "─" * 65)
