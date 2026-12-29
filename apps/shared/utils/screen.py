import sys

DEV_SIZE = (1920, 1080)

def screen_size() -> tuple[int, int]:
    if sys.platform == "win32":
        import ctypes

        user32 = ctypes.windll.user32
        user32.SetProcessDPIAware()  # evita el borroso por el escalado de Windows
        return user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)

    return DEV_SIZE