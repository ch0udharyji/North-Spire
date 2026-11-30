import json

DATA_FILE = "participants_data.json"
TEAMS_FILE = "generated_teams.json"


def load_participants(filepath=DATA_FILE):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"  ⚠️ Warning: '{filepath}' contains invalid JSON data. Starting with an empty list.")
        return []
    except Exception as e:
        print(f"  ❌ Unexpected error reading '{filepath}': {e}")
        return []


def save_participants(participants, filepath=DATA_FILE):
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(participants, f, indent=4)
        print(f"  💾 Successfully saved {len(participants)} participant record(s) to '{filepath}'.")
        return True
    except (IOError, PermissionError) as e:
        print(f"  ❌ Error saving participants to '{filepath}': {e}")
        return False


def add_participant(participant, filepath=DATA_FILE):
    participants = load_participants(filepath)
    new_name = participant.get("name", "").strip().lower()

    for p in participants:
        if p.get("name", "").strip().lower() == new_name:
            print(f"  ❌ Participant '{participant.get('name')}' is already registered!")
            return False

    participants.append(participant)
    return save_participants(participants, filepath)


def remove_participant(name, filepath=DATA_FILE):
    participants = load_participants(filepath)
    target_name = name.strip().lower()
    filtered = [p for p in participants if p.get("name", "").strip().lower() != target_name]

    if len(filtered) < len(participants):
        save_participants(filtered, filepath)
        print(f"  🗑️ Participant '{name}' has been successfully removed.")
        return True

    print(f"  ❌ No participant found with the name '{name}'.")
    return False


def list_all_participants(filepath=DATA_FILE):
    participants = load_participants(filepath)

    print("\n" + "=" * 75)
    print(f"        📋 REGISTERED PARTICIPANTS DIRECTORY ({len(participants)} Total)")
    print("=" * 75)

    if not participants:
        print("  (No participants registered yet.)")
        print("=" * 75 + "\n")
        return 0

    print(f"  {'#':<3} | {'Name':<20} | {'Exp Level':<12} | {'Skills (Top 3)':<20} | {'Work Pref'}")
    print("  " + "─" * 70)

    for i, p in enumerate(participants, start=1):
        name = p.get("name", "Unknown")
        exp = f"Level {p.get('experience_level', 1)}"
        skills = ", ".join(p.get("skills", [])[:3])
        pref = p.get("work_preference", "N/A")
        print(f"  {i:<3} | {name:<20} | {exp:<12} | {skills:<20} | {pref}")

    print("=" * 75 + "\n")
    return len(participants)


def export_teams(chosen_arrangement, filepath=TEAMS_FILE):
    export_payload = [
        {
            "team_number": idx,
            "team_size": len(team),
            "members": [
                {
                    "name": m.get("name"),
                    "skills": m.get("skills", []),
                    "preferred_roles": m.get("preferred_roles", []),
                    "experience_level": m.get("experience_level", 1),
                    "work_preference": m.get("work_preference", "N/A")
                }
                for m in team
            ]
        }
        for idx, team in enumerate(chosen_arrangement, start=1)
    ]

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(export_payload, f, indent=4)
        print(f"\n  🎉 Export Complete! Finalized hackathon teams saved to '{filepath}'.")
        return True
    except Exception as e:
        print(f"  ❌ Error exporting teams to '{filepath}': {e}")
        return False
