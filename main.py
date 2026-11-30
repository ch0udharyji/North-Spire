import sys
from storage import load_participants, add_participant
from profiles import create_full_profile
from organizer import organizer_menu
from ui_utils import clear_screen, pause


def display_banner():
    print("""
╔═══════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                                   ║
║   ███╗   ██╗  ██████╗  ██████╗  ████████╗ ██╗  ██╗ ███████╗ ██████╗  ██╗ ██████╗  ███████╗        ║
║   ████╗  ██║ ██╔═══██╗ ██╔══██╗ ╚══██╔══╝ ██║  ██║ ██╔════╝ ██╔══██╗ ██║ ██╔══██╗ ██╔════╝        ║
║   ██╔██╗ ██║ ██║   ██║ ██████╔╝    ██║    ███████║ ███████╗ ██████╔╝ ██║ ██████╔╝ █████╗          ║
║   ██║╚██╗██║ ██║   ██║ ██╔══██╗    ██║    ██╔══██║ ╚════██║ ██╔═══╝  ██║ ██╔══██╗ ██╔══╝          ║
║   ██║ ╚████║ ╚██████╔╝ ██║  ██║    ██║    ██║  ██║ ███████║ ██║      ██║ ██║  ██║ ███████╗        ║
║   ╚═╝  ╚═══╝  ╚═════╝  ╚═╝  ╚═╝    ╚═╝    ╚═╝  ╚═╝ ╚══════╝ ╚═╝      ╚═╝ ╚═╝  ╚═╝ ╚══════╝        ║
║                                                                                                   ║
║                    Intelligent Hackathon Team Formation & Compatibility System                    ║
║                              Bennett University | Course: 2026CSAE100                             ║
╚═══════════════════════════════════════════════════════════════════════════════════════════════════╝
    """)


def _register_participant():
    new_profile = create_full_profile()
    success = add_participant(new_profile)
    clear_screen()
    print("\n" + "=" * 65)
    if success:
        print(f"  🎉 Welcome aboard, {new_profile['name']}!")
        print("  Your profile and compatibility quiz responses have been saved.")
    else:
        print(f"  ℹ️ Profile for '{new_profile['name']}' could not be saved (duplicate).")
    print("=" * 65)
    pause("\n  Press [Enter] to return to Main Menu...")


def _run_safe(label, fn):
    clear_screen()
    try:
        fn()
    except KeyboardInterrupt:
        clear_screen()
        print(f"\n  ⚠️ {label} interrupted.")
        pause("  Press [Enter] to return to Main Menu...")
    except Exception as e:
        clear_screen()
        print(f"\n  ❌ An error occurred during {label.lower()}: {e}")
        pause("  Press [Enter] to return to Main Menu...")


def main():
    while True:
        clear_screen()
        display_banner()

        initial_records = load_participants()
        print(f"  ⚡ System Initialized | Currently {len(initial_records)} participant record(s) loaded.\n")

        print("─" * 70)
        print("                           MAIN ROLE SELECTION")
        print("─" * 70)
        print("  Please select your role to proceed:")
        print("    [1] Participant  (Register, Build Profile & Take Quiz)")
        print("    [2] Organizer    (Manage Pool, Analyze Skills & Form Teams)")
        print("    [3] Exit System")
        print("─" * 70)

        choice = input("\n  Enter your choice (1/2/3): ").strip()

        if choice == "1":
            _run_safe("Profile registration", _register_participant)
        elif choice == "2":
            _run_safe("Organizer session", organizer_menu)
        elif choice == "3":
            clear_screen()
            print("\n" + "=" * 65)
            print("  🌟 Thank you for using NORTHSPIRE!")
            print("  Empowering collaborative innovation at hackathons. Goodbye!")
            print("=" * 65 + "\n")
            sys.exit(0)
        else:
            print("\n  ❌ Invalid selection! Please enter '1', '2', or '3'.")
            pause("  Press [Enter] to try again...")


if __name__ == "__main__":
    main()


