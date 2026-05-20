#!/usr/bin/env python3
"""Pomodoro CLI — temporizador de trabajo/descanso en la terminal."""

import time
import sys
import os

try:
    from colorama import Fore, Style, init as colorama_init
    colorama_init()
    RED    = Fore.RED
    GREEN  = Fore.GREEN
    YELLOW = Fore.YELLOW
    CYAN   = Fore.CYAN
    BOLD   = Style.BRIGHT
    RESET  = Style.RESET_ALL
except ImportError:
    RED = GREEN = YELLOW = CYAN = BOLD = RESET = ""

try:
    from plyer import notification as _plyer_notif
    def _desktop_notify(title, msg):
        _plyer_notif.notify(title=title, message=msg, app_name="Pomodoro", timeout=6)
except ImportError:
    def _desktop_notify(title, msg):
        pass

try:
    import winsound
    def beep(freq=880, duration=600):
        winsound.Beep(freq, duration)
except ImportError:
    def beep(freq=880, duration=600):
        sys.stdout.write("\a")
        sys.stdout.flush()


WORK_MINUTES        = 25
SHORT_BREAK_MINUTES = 5
LONG_BREAK_MINUTES  = 15
SESSIONS_BEFORE_LONG = 4

BANNER = f"""{BOLD}{RED}
  ██████╗  ██████╗ ███╗   ███╗ ██████╗ ██████╗  ██████╗ ██████╗  ██████╗
  ██╔══██╗██╔═══██╗████╗ ████║██╔═══██╗██╔══██╗██╔═══██╗██╔══██╗██╔═══██╗
  ██████╔╝██║   ██║██╔████╔██║██║   ██║██║  ██║██║   ██║██████╔╝██║   ██║
  ██╔═══╝ ██║   ██║██║╚██╔╝██║██║   ██║██║  ██║██║   ██║██╔══██╗██║   ██║
  ██║     ╚██████╔╝██║ ╚═╝ ██║╚██████╔╝██████╔╝╚██████╔╝██║  ██║╚██████╔╝
  ╚═╝      ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝ ╚═════╝
{RESET}"""


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def fmt_time(seconds):
    m, s = divmod(seconds, 60)
    return f"{m:02d}:{s:02d}"


def progress_bar(elapsed, total, width=40):
    filled = int(width * elapsed / total)
    bar = "█" * filled + "░" * (width - filled)
    pct = int(100 * elapsed / total)
    return f"[{bar}] {pct:3d}%"


def countdown(total_seconds, label, color, session_info):
    start = time.time()
    while True:
        elapsed = time.time() - start
        remaining = total_seconds - elapsed
        if remaining <= 0:
            break

        clear()
        print(BANNER)
        print(f"  {BOLD}{session_info}{RESET}\n")
        print(f"  {color}{BOLD}{label}{RESET}")
        print()

        big_time = fmt_time(int(remaining))
        # Show time in large-ish format
        print(f"  {color}{BOLD}        {big_time}{RESET}")
        print()
        print(f"  {progress_bar(elapsed, total_seconds)}")
        print()
        print(f"  {YELLOW}Ctrl+C para salir   |   q + Enter para pausar{RESET}")

        time.sleep(0.5)

    # Tiempo terminado
    clear()
    print(BANNER)
    print(f"  {BOLD}{session_info}{RESET}\n")
    print(f"  {GREEN}{BOLD}  ✓ ¡{label} terminado!{RESET}\n")


def wait_for_start(prompt):
    print(f"  {CYAN}{prompt}{RESET}")
    try:
        input()
    except KeyboardInterrupt:
        print(f"\n  {YELLOW}¡Hasta luego!{RESET}\n")
        sys.exit(0)


def main():
    session = 0
    total_sessions = 0

    clear()
    print(BANNER)
    print(f"  {BOLD}Bienvenido al Pomodoro CLI{RESET}")
    print(f"  {CYAN}Trabajo: {WORK_MINUTES} min  |  Descanso corto: {SHORT_BREAK_MINUTES} min  |  Descanso largo: {LONG_BREAK_MINUTES} min{RESET}")
    print()
    wait_for_start("Presiona Enter para comenzar tu primera sesión...")

    while True:
        session += 1
        total_sessions += 1
        info = f"Sesión #{total_sessions}  ({session}/{SESSIONS_BEFORE_LONG} antes del descanso largo)"

        # --- TRABAJO ---
        countdown(
            WORK_MINUTES * 60,
            f"🍅 Bloque de trabajo — {WORK_MINUTES} minutos",
            RED,
            info,
        )
        beep(880, 500)
        _desktop_notify("¡Pomodoro terminado!", f"Sesión #{total_sessions} completa. ¡Tómate un descanso!")

        # --- DESCANSO ---
        if session >= SESSIONS_BEFORE_LONG:
            session = 0
            break_minutes = LONG_BREAK_MINUTES
            break_label = f"☕ Descanso largo — {LONG_BREAK_MINUTES} minutos"
            break_color  = CYAN
        else:
            break_minutes = SHORT_BREAK_MINUTES
            break_label = f"🌿 Descanso corto — {SHORT_BREAK_MINUTES} minutos"
            break_color  = GREEN

        wait_for_start(f"Presiona Enter para iniciar el descanso ({break_minutes} min)...")

        countdown(break_minutes * 60, break_label, break_color, info)
        beep(660, 400)
        _desktop_notify("¡Descanso terminado!", "Hora de volver al trabajo.")

        wait_for_start("Presiona Enter para el siguiente bloque de trabajo...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {YELLOW}¡Hasta luego! Sigue siendo productivo.{RESET}\n")
        sys.exit(0)

