import sys

def main() -> None:
    if "--selftest" in sys.argv:
        from apps.curiosities.selftest import run as run_selftest
        sys.exit(0 if run_selftest() else 1)

    from apps.curiosities.app import run as run_curiosities
    from apps.shared.ui.window import Window

    window = Window()
    try:
        run_curiosities(window)
    finally:
        window.close()


if __name__ == "__main__":
    main()