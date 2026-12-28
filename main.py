import sys

def main() -> None:
    if "--selftest" in sys.argv:
        from apps.curiosities.selftest import run as run_selftest
        sys.exit(0 if run_selftest() else 1)

    from apps.launcher.menu import run_menu
    from apps.shared.ui.window import Window

    window = Window()
    try:
        run_menu(window)
    finally:
        window.close()

if __name__ == "__main__":
    main()