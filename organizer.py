from storage import load_participants, list_all_participants, remove_participant, export_teams
from analysis import print_analysis_report
from matching import generate_teams, display_team_suggestions
from ui_utils import clear_screen, pause, print_screen_header


def get_team_size(num_participants):
    max_possible = min(num_participants, 6)
    while True:
        try:
            size = int(input(f"  Enter required team size (2 to {max_possible}): ").strip())
            if 2 <= size <= max_possible:
                return size
            print(f"  ❌ Invalid team size! Must be between 2 and {max_possible}.\n")
        except ValueError:
            print("  ❌ Please enter a valid whole number.\n")


def get_lock_rules(participants):
    lock_together = []
    lock_apart = []

    clear_screen()
    print_screen_header("ORGANIZER SETTINGS", "Step 2: Lock Rules & Preferences")
    print("  Registered Participants in Pool:\n")
    for idx, p in enumerate(participants, start=1):
        print(f"    [{idx:>2}] {p['name']}")

    if input("\n  Do you wish to set custom lock rules? (y/n): ").strip().lower() not in ("y", "yes"):
        return lock_together, lock_apart

    while True:
        clear_screen()
        print_screen_header("CONFIGURING LOCK RULES", f"{len(lock_together)} Together | {len(lock_apart)} Apart")
        for idx, p in enumerate(participants, start=1):
            print(f"    [{idx:>2}] {p['name']}")

        print("\n  Rule Types:")
        print("    [1] Lock Together (Members MUST be on the same team)")
        print("    [2] Lock Apart    (Members MUST NOT be on the same team)")
        print("    [3] Done adding rules (Proceed)")

        choice = input("\n  Select rule type (1-3): ").strip()
        if choice == "3":
            break
        if choice not in ("1", "2"):
            print("  ❌ Please select 1, 2, or 3.")
            pause()
            continue

        try:
            p1_idx = int(input(f"  Enter first participant number (1-{len(participants)}): ").strip())
            p2_idx = int(input(f"  Enter second participant number (1-{len(participants)}): ").strip())

            if p1_idx == p2_idx:
                print("  ❌ Cannot pair a participant with themselves!")
                pause()
                continue

            if not (1 <= p1_idx <= len(participants)) or not (1 <= p2_idx <= len(participants)):
                print("  ❌ Invalid participant selection index.")
                pause()
                continue

            name1 = participants[p1_idx - 1]["name"]
            name2 = participants[p2_idx - 1]["name"]
            pair = (name1, name2)

            if choice == "1":
                lock_together.append(pair)
                print(f"\n  ✅ Added Rule: [{name1}] & [{name2}] must stay TOGETHER.")
            else:
                lock_apart.append(pair)
                print(f"\n  ✅ Added Rule: [{name1}] & [{name2}] will be separated (APART).")
            pause()
        except ValueError:
            print("  ❌ Please enter valid numerical indices.")
            pause()

    return lock_together, lock_apart


def manage_participants_menu():
    while True:
        clear_screen()
        print_screen_header("PARTICIPANT MANAGEMENT", "View & Edit Active Roster")
        print("    [1] View All Registered Participants")
        print("    [2] Remove a Participant by Name")
        print("    [3] Return to Organizer Menu")

        choice = input("\n  Enter choice (1-3): ").strip()
        if choice == "1":
            clear_screen()
            list_all_participants()
            pause("  Press [Enter] to return to roster menu...")
        elif choice == "2":
            clear_screen()
            list_all_participants()
            name = input("  Enter the exact full name of the participant to remove: ").strip()
            if name:
                remove_participant(name)
            pause("  Press [Enter] to continue...")
        elif choice == "3":
            break
        else:
            print("  ❌ Invalid choice. Please enter 1, 2, or 3.")
            pause()


def _run_team_generation(participants):
    if len(participants) < 2:
        clear_screen()
        print("\n  ❌ Insufficient participants! Need at least 2 registered participants to form teams.")
        print(f"  Current registered count: {len(participants)}")
        pause("  Press [Enter] to return to Organizer Panel...")
        return

    configure = True
    while True:
        if configure:
            clear_screen()
            print_screen_header("TEAM GENERATION WIZARD", f"Step 1: Team Size ({len(participants)} Participants Total)")
            team_size = get_team_size(len(participants))
            lock_together, lock_apart = get_lock_rules(participants)
            configure = False

        clear_screen()
        print("\n  ⚙️ Computing optimal combinatorial teams with constraints...")
        suggestions = generate_teams(
            participants=participants,
            team_size=team_size,
            lock_together=lock_together,
            lock_apart=lock_apart,
            num_suggestions=3
        )

        clear_screen()
        display_team_suggestions(suggestions)

        if not suggestions:
            pause("  Press [Enter] to return to Organizer Panel...")
            break

        satisfied = input("  Are you satisfied with any of these team configurations? (y/n): ").strip().lower()
        if satisfied in ("y", "yes"):
            opt_num = input(f"  Select which option to finalize and export (1-{len(suggestions)}): ").strip()
            try:
                chosen_idx = int(opt_num) - 1
                selected = suggestions[chosen_idx][0] if 0 <= chosen_idx < len(suggestions) else suggestions[0][0]
            except ValueError:
                selected = suggestions[0][0]

            clear_screen()
            export_teams(selected)
            pause("\n  Press [Enter] to return to Organizer Panel...")
            break

        print("\n  Options for refinement:")
        print("    [1] Re-shuffle & regenerate with same parameters")
        print("    [2] Modify team size and lock constraints")
        print("    [3] Cancel and return to Organizer Menu")
        regen = input("\n  Select option (1-3): ").strip()

        if regen == "2":
            configure = True
        elif regen == "3":
            break


def organizer_menu():
    while True:
        clear_screen()
        print_screen_header("🎛️ ORGANIZER CONTROL PANEL 🎛️", "Hackathon Team Formation & Analytics")
        print("  Please select an operation:")
        print("    [1] View Registered Participants Table")
        print("    [2] Manage Participant Roster (Remove Registrants)")
        print("    [3] Run Full Skill Coverage & Gap Analytics")
        print("    [4] Generate & Optimize Hackathon Teams")
        print("    [5] Return to Main Menu")

        choice = input("\n  Enter choice (1-5): ").strip()

        if choice == "1":
            clear_screen()
            list_all_participants()
            pause("  Press [Enter] to return to Organizer Panel...")
        elif choice == "2":
            manage_participants_menu()
        elif choice == "3":
            clear_screen()
            participants = load_participants()
            if not participants:
                print("\n  ❌ No participants registered yet! Register participants first.")
            else:
                print_analysis_report(participants)
            pause("  Press [Enter] to return to Organizer Panel...")
        elif choice == "4":
            _run_team_generation(load_participants())
        elif choice == "5":
            break
        else:
            print("  ❌ Invalid choice. Please enter a number from 1 to 5.")
            pause()
