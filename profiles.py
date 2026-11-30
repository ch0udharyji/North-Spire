from models import (
    VALID_SKILLS, VALID_INTERESTS, VALID_ROLES,
    EXPERIENCE_LEVELS, WORK_PREFERENCES, create_participant_profile
)
from quiz import run_quiz, display_quiz_results
from ui_utils import clear_screen, pause, print_screen_header


def display_options(options_list):
    for i, option in enumerate(options_list, start=1):
        print(f"    [{i:>2}] {option}")


def get_valid_name():
    while True:
        name = input("  Enter your full name: ").strip()
        if not name:
            print("  ❌ Name cannot be empty. Please try again.\n")
        elif not name.replace(" ", "").isalpha():
            print("  ❌ Name must contain only alphabetic letters and spaces.\n")
        else:
            return name.title()


def select_multiple(options, item_name, max_items):
    display_options(options)
    while True:
        try:
            raw = input(f"\n  Enter {item_name} numbers separated by commas: ").strip()
            selected = []
            for part in raw.split(","):
                if not part.strip():
                    continue
                num = int(part.strip())
                if not 1 <= num <= len(options):
                    raise IndexError(num)
                val = options[num - 1]
                if val not in selected:
                    selected.append(val)

            if not selected:
                print(f"  ❌ You must select at least 1 {item_name}.")
            elif len(selected) > max_items:
                print(f"  ❌ Maximum {max_items} {item_name}s allowed. Please try again.")
            else:
                return selected
        except ValueError:
            print("  ❌ Invalid input. Please enter numbers separated by commas.")
        except IndexError as e:
            print(f"  ❌ Invalid number: {e}. Must be 1 to {len(options)}.")


def select_single(options, label):
    display_options(options)
    while True:
        try:
            choice = int(input(f"\n  Enter your {label} (1-{len(options)}): ").strip())
            if 1 <= choice <= len(options):
                return choice
            print(f"  ❌ Please enter a number between 1 and {len(options)}.")
        except ValueError:
            print("  ❌ Please enter a valid whole number.")


def _run_step(step, subtitle, description, prompt_fn):
    clear_screen()
    print_screen_header("PARTICIPANT REGISTRATION", f"Step {step} of 6: {subtitle}")
    if description:
        print(f"  {description}\n")
    return prompt_fn()


def create_full_profile():
    name = _run_step(1, "Basic Details", "", get_valid_name)
    skills = _run_step(
        2, f"Technical Skills for {name}",
        "Choose 1 to 5 skills that best describe your coding toolkit:",
        lambda: select_multiple(VALID_SKILLS, "skill", 5)
    )
    interests = _run_step(
        3, f"Hackathon Interests for {name}",
        "Choose 1 to 3 domain interests you'd like to work on:",
        lambda: select_multiple(VALID_INTERESTS, "interest", 3)
    )
    experience_level = _run_step(
        4, f"Experience Level for {name}",
        "Indicate your programming experience background:",
        lambda: select_single(list(EXPERIENCE_LEVELS.values()), "experience level")
    )
    preferred_roles = _run_step(
        5, f"Desired Team Roles for {name}",
        "Select 1 to 3 roles you wish to undertake during the hackathon:",
        lambda: select_multiple(VALID_ROLES, "role", 3)
    )
    work_preference = _run_step(
        6, f"Working Style for {name}",
        "Specify your preferred collaboration environment:",
        lambda: WORK_PREFERENCES[select_single(WORK_PREFERENCES, "preference") - 1]
    )

    clear_screen()
    print_screen_header("PARTICIPANT REGISTRATION", "Part 1 Complete!")
    print(f"  ✅ Basic details for '{name}' successfully collected.")
    print("  ⚡ Next, complete the 10-question compatibility quiz to determine your working synergy.")
    pause("\n  Press [Enter] to start Compatibility Quiz...")

    quiz_scores = run_quiz()
    display_quiz_results(quiz_scores)
    pause("\n  Press [Enter] to review your finalized participant profile...")

    profile = create_participant_profile(
        name=name,
        skills=skills,
        interests=interests,
        experience_level=experience_level,
        preferred_roles=preferred_roles,
        work_preference=work_preference,
        quiz_scores=quiz_scores
    )

    clear_screen()
    print_screen_header("🎉 PROFILE CREATION SUMMARY 🎉", "Review & Confirmation")
    print(f"  • Full Name:           {profile['name']}")
    print(f"  • Technical Skills:    {', '.join(profile['skills'])}")
    print(f"  • Domain Interests:    {', '.join(profile['interests'])}")
    print(f"  • Experience Level:    {EXPERIENCE_LEVELS[profile['experience_level']]}")
    print(f"  • Preferred Roles:     {', '.join(profile['preferred_roles'])}")
    print(f"  • Working Style:       {profile['work_preference']}")
    print("  • Quiz Trait Index:    " + ", ".join(f"{k[:4]}:{v:.2f}" for k, v in profile["quiz_scores"].items()))
    print("\n  " + "═" * 68)
    pause("\n  Press [Enter] to finalize registration and save profile...")

    return profile
