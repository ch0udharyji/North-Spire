import sys
from models import validate_participant_data
from analysis import analyse_skill_coverage
from matching import check_lock_rules, generate_teams
from storage import load_participants


def run_tests():
    print("=" * 75)
    print("           🧪 NORTHSPIRE AUTOMATED SYSTEM VERIFICATION 🧪")
    print("=" * 75)

    test_results = []

    print("\n[Test 1] Normal Input Case: Validating complete participant profile")
    valid_participant = {
        "name": "Dev Test",
        "skills": ["Python", "SQL"],
        "interests": ["AI/ML"],
        "experience_level": 2,
        "preferred_roles": ["Backend Developer"],
        "work_preference": "Remote",
        "quiz_scores": {
            "communication": 0.8,
            "problem_solving": 0.85,
            "leadership": 0.7,
            "work_habits": 0.75,
            "collaboration": 0.9
        }
    }
    is_valid, msg = validate_participant_data(valid_participant)
    t1_pass = is_valid is True and msg == ""
    test_results.append(("Test 1 (Normal)", "Validation passes (True, '')", "PASS" if t1_pass else "FAIL"))
    print(f"  Result: {'PASS' if t1_pass else 'FAIL'} - Valid profile correctly recognized.")

    print("\n[Test 2] Normal Case: Skill coverage analysis for a prospective team")
    sample_team = [
        {"name": "Member A", "skills": ["Python", "SQL"], "preferred_roles": ["Backend Developer"]},
        {"name": "Member B", "skills": ["React", "HTML/CSS"], "preferred_roles": ["Frontend Developer"]}
    ]
    gaps = analyse_skill_coverage(sample_team)["skill_gaps"]
    t2_pass = gaps == {"UI/UX Designer", "Presenter"}
    test_results.append(("Test 2 (Normal)", "Detect gaps: UI/UX Designer & Presenter", "PASS" if t2_pass else "FAIL"))
    print(f"  Result: {'PASS' if t2_pass else 'FAIL'} - Gaps detected accurately: {gaps}")

    print("\n[Test 3] Boundary Case: Forming minimum-sized teams (size = 2)")
    participants = load_participants()
    suggestions = generate_teams(participants[:4], team_size=2, num_suggestions=1)
    t3_pass = len(suggestions) > 0 and len(suggestions[0][0]) == 2
    test_results.append(("Test 3 (Boundary)", "Generates 2 teams of 2 members each", "PASS" if t3_pass else "FAIL"))
    print(f"  Result: {'PASS' if t3_pass else 'FAIL'} - Smallest valid team size partitioned properly.")

    print("\n[Test 4] Boundary / Special Case: Lock rules validation")
    team_a = ["Aditi Sharma", "Shubham Choudhary", "Rohan Gupta"]
    valid_team = check_lock_rules(team_a, [("Aditi Sharma", "Shubham Choudhary")], [])
    conflict_team = check_lock_rules(team_a, [], [("Shubham Choudhary", "Rohan Gupta")])
    t4_pass = (valid_team is True) and (conflict_team is False)
    test_results.append(("Test 4 (Special)", "check_lock_rules returns False", "PASS" if t4_pass else "FAIL"))
    print(f"  Result: {'PASS' if t4_pass else 'FAIL'} - Constraints successfully enforce rules.")

    print("\n[Test 5] Invalid Input Case: Corrupted profile with out-of-range score")
    corrupt_participant = {
        "name": "Hacker",
        "skills": ["Python"],
        "interests": ["AI/ML"],
        "experience_level": 2,
        "preferred_roles": ["Backend Developer"],
        "work_preference": "Remote",
        "quiz_scores": {
            "communication": 1.5,
            "problem_solving": 0.8,
            "leadership": 0.7,
            "work_habits": 0.75,
            "collaboration": 0.9
        }
    }
    is_valid_inv, msg_inv = validate_participant_data(corrupt_participant)
    t5_pass = (is_valid_inv is False) and ("between 0.0 and 1.0" in msg_inv)
    test_results.append(("Test 5 (Invalid)", "Reject with score range error", "PASS" if t5_pass else "FAIL"))
    print(f"  Result: {'PASS' if t5_pass else 'FAIL'} - Invalid input properly caught: {msg_inv}")

    print("\n" + "=" * 80)
    print("                📋 SECTION 8 PROJECT REPORT TESTING TABLE 📋")
    print("=" * 80)
    print(f"{'#':<3} | {'Test Input':<22} | {'Expected Output':<25} | {'Result'}")
    print("─" * 80)
    for idx, (t_name, t_exp, t_res) in enumerate(test_results, start=1):
        print(f"{idx:<3} | {t_name:<22} | {t_exp:<25} | {t_res}")
    print("=" * 80 + "\n")

    return all(res == "PASS" for _, _, res in test_results)


if __name__ == "__main__":
    sys.exit(0 if run_tests() else 1)
