from models import ESSENTIAL_ROLES


def analyse_individual(participant):
    name = participant["name"]
    quiz = participant.get("quiz_scores", {})
    skills = participant.get("skills", [])
    roles = participant.get("preferred_roles", [])
    exp = participant.get("experience_level", 1)

    primary_strength = max(quiz, key=quiz.get) if quiz else "Balanced"
    highest_score = quiz.get(primary_strength, 0.0)

    skills_lower = [s.lower() for s in skills]
    recommended_role = roles[0] if roles else "General Contributor"

    if any(s in skills_lower for s in ("react", "html/css", "javascript")):
        recommended_role = "Frontend Developer"
    elif any(s in skills_lower for s in ("node.js", "sql", "java", "c++")):
        recommended_role = "Backend Developer"
    elif any(s in skills_lower for s in ("machine learning", "data science")):
        recommended_role = "ML Engineer"
    elif "ui/ux design" in skills_lower:
        recommended_role = "UI/UX Designer"
    elif quiz.get("leadership", 0) >= 0.8:
        recommended_role = "Project Manager"

    return {
        "name": name,
        "primary_strength": primary_strength.replace("_", " ").title(),
        "highest_score": round(highest_score, 2),
        "expertise_areas": skills,
        "experience_level": exp,
        "recommended_role": recommended_role
    }


def analyse_skill_coverage(team_members):
    total_skills = set()
    total_roles = set()

    for member in team_members:
        total_skills.update(member.get("skills", []))
        total_roles.update(member.get("preferred_roles", []))

    covered_essential_roles = total_roles & ESSENTIAL_ROLES
    skill_gaps = ESSENTIAL_ROLES - total_roles
    coverage_score = len(covered_essential_roles) / len(ESSENTIAL_ROLES) if ESSENTIAL_ROLES else 1.0

    return {
        "total_skills": total_skills,
        "total_roles": total_roles,
        "covered_essential_roles": covered_essential_roles,
        "skill_gaps": skill_gaps,
        "coverage_score": round(coverage_score, 2)
    }


def detect_overlaps(team_members):
    overlaps = []
    n = len(team_members)

    for i in range(n):
        for j in range(i + 1, n):
            common_skills = set(team_members[i].get("skills", [])) & set(team_members[j].get("skills", []))
            if common_skills:
                overlaps.append((team_members[i]["name"], team_members[j]["name"], common_skills))

    return overlaps


def print_analysis_report(team_members):
    print("\n" + "=" * 65)
    print("         🔍 TEAM SKILL & COMPATIBILITY ANALYSIS REPORT 🔍")
    print("=" * 65)

    if not team_members:
        print("  ❌ No participants provided for analysis.")
        print("=" * 65)
        return

    print("\n[1] Individual Participant Breakdown:")
    print(f"  {'Name':<20} | {'Primary Strength':<18} | {'Score':<6} | {'Recommended Role'}")
    print("  " + "-" * 62)
    for member in team_members:
        indiv = analyse_individual(member)
        print(f"  {indiv['name']:<20} | {indiv['primary_strength']:<18} | {indiv['highest_score']:<6.2f} | {indiv['recommended_role']}")

    coverage = analyse_skill_coverage(team_members)
    print("\n[2] Collective Competencies & Coverage:")
    print(f"  • Unique Skills Pool ({len(coverage['total_skills'])}): {', '.join(sorted(coverage['total_skills']))}")
    covered = ", ".join(sorted(coverage["covered_essential_roles"])) or "None"
    print(f"  • Covered Essential Roles: {covered}")
    print(f"  • Skill Coverage Score: {coverage['coverage_score'] * 100:.1f}%")

    gaps = coverage["skill_gaps"]
    print("\n[3] Detected Competency Gaps:")
    if gaps:
        print(f"  ⚠️ Warning: Team is missing {len(gaps)} essential role(s): {', '.join(sorted(gaps))}")
    else:
        print("  ✅ Excellent! All core hackathon competencies are represented.")

    overlaps = detect_overlaps(team_members)
    print("\n[4] Skill Overlaps & Redundancies:")
    if overlaps:
        for name1, name2, shared in overlaps:
            print(f"  ℹ️  {name1} & {name2} both know: {', '.join(sorted(shared))}")
    else:
        print("  ✅ Balanced diversity! No excessive skill overlaps found.")

    print("=" * 65 + "\n")
