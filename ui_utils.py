import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause(prompt="\n  Press [Enter] to continue..."):
    try:
        input(prompt)
    except (KeyboardInterrupt, EOFError):
        pass


def print_screen_header(title, subtitle=None, width=72):
    print("╔" + "═" * (width - 2) + "╗")
    print(f"║  {title.center(width - 6)}  ║")
    if subtitle:
        print(f"║  {subtitle.center(width - 6)}  ║")
    print("╚" + "═" * (width - 2) + "╝\n")
