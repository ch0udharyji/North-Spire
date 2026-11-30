from itertools import combinations
import random
from analysis import analyse_skill_coverage, detect_overlaps


def check_lock_rules(team_names, lock_together, lock_apart):
    team_set = set(team_names)
    for p1, p2, *_ in lock_together:
        if (p1 in team_set) != (p2 in team_set):
            return False
    for p1, p2, *_ in lock_apart:
        if p1 in team_set and p2 in team_set:
            return False
    return True


def calculate_pairwise_compatibility(member1, member2):
    scores1 = member1.get("quiz_scores", {})
    scores2 = member2.get("quiz_scores", {})
    traits = ("communication", "problem_solving", "leadership", "work_habits", "collaboration")

    avg_diff = sum(abs(scores1.get(t, 0.5) - scores2.get(t, 0.5)) for t in traits) / len(traits)
    score = 1.0 - avg_diff

    if scores1.get("leadership", 0.5) >= 0.8 and scores2.get("leadership", 0.5) >= 0.8:
        score -= 0.15

    pref1 = member1.get("work_preference", "")
    if pref1 and pref1 == member2.get("work_preference", ""):
        score += 0.10

    return max(0.0, min(1.0, round(score, 3)))


def calculate_skill_balance_score(team_members):
    if not team_members:
        return 0.0

    base_score = analyse_skill_coverage(team_members)["coverage_score"]
    overlaps = detect_overlaps(team_members)
    if len(overlaps) > len(team_members):
        base_score -= 0.05 * (len(overlaps) - len(team_members))

    if len({m.get("experience_level", 1) for m in team_members}) >= 2:
        base_score += 0.10

    return max(0.0, min(1.0, round(base_score, 3)))


def calculate_team_compatibility(team_members):
    if len(team_members) < 2:
        return 1.0

    pairs = list(combinations(team_members, 2))
    avg_pairwise = sum(calculate_pairwise_compatibility(m1, m2) for m1, m2 in pairs) / len(pairs)
    skill_balance = calculate_skill_balance_score(team_members)
    return round((0.60 * avg_pairwise) + (0.40 * skill_balance), 3)


def partition_into_teams(participants, team_size, lock_together, lock_apart):
    n = len(participants)
    num_teams = n // team_size
    remainder = n % team_size

    pool = list(participants)
    random.shuffle(pool)

    teams = []
    start_idx = 0
    for i in range(num_teams):
        current_size = team_size + (1 if i < remainder else 0)
        team = pool[start_idx:start_idx + current_size]
        if not check_lock_rules([m["name"] for m in team], lock_together, lock_apart):
            return None
        teams.append(team)
        start_idx += current_size

    return teams


def generate_teams(participants, team_size, lock_together=None, lock_apart=None, num_suggestions=3):
    lock_together = lock_together or []
    lock_apart = lock_apart or []

    if len(participants) < team_size:
        print(f"  ❌ Not enough participants ({len(participants)}) to form teams of size {team_size}.")
        return []

    valid_arrangements = []
    seen_fingerprints = set()

    for _ in range(250):
        partition = partition_into_teams(participants, team_size, lock_together, lock_apart)
        if partition is None:
            continue

        fingerprint = tuple(sorted(
            tuple(sorted(m["name"] for m in team)) for team in partition
        ))
        if fingerprint not in seen_fingerprints:
            seen_fingerprints.add(fingerprint)
            team_scores = [calculate_team_compatibility(team) for team in partition]
            arrangement_score = round(sum(team_scores) / len(team_scores), 3)
            valid_arrangements.append((partition, arrangement_score))

    valid_arrangements.sort(key=lambda item: item[1], reverse=True)
    return valid_arrangements[:num_suggestions]


def display_team_suggestions(suggestions):
    if not suggestions:
        print("\n  ⚠️ Could not find any valid team arrangement satisfying all constraints.")
        print("  Tip: Try adjusting the team size or loosening lock rules.")
        return

    print("\n" + "=" * 70)
    print("        🏆 RANKED TEAM ARRANGEMENT RECOMMENDATIONS 🏆")
    print("=" * 70)

    for rank, (arrangement, overall_score) in enumerate(suggestions, start=1):
        print(f"\n{'─' * 70}")
        print(f"  ⭐ OPTION #{rank} — Overall Arrangement Compatibility: {overall_score * 100:.1f}%")
        print(f"{'─' * 70}")

        for t_idx, team in enumerate(arrangement, start=1):
            t_score = calculate_team_compatibility(team)
            gaps = analyse_skill_coverage(team)["skill_gaps"]

            print(f"\n  [Team {t_idx}] (Score: {t_score * 100:.1f}%) | Size: {len(team)}")
            for member in team:
                roles_str = ", ".join(member.get("preferred_roles", []))
                skills_str = ", ".join(member.get("skills", [])[:3])
                print(f"    • {member['name']:<18} | Role: {roles_str:<22} | Skills: {skills_str}")

            if gaps:
                print(f"    ⚠️ Gaps: Missing {', '.join(gaps)}")
            else:
                print("    ✅ Full core role coverage!")

    print("\n" + "=" * 70 + "\n")

