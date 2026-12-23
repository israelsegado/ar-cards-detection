import sys


def main() -> None:
    if "--selftest" in sys.argv:
        from apps.curiosities.selftest import run
        sys.exit(0 if run() else 1)

    from apps.curiosities.app import main as run_app
    run_app()


if __name__ == "__main__":
    main()