# autoclicker_pc.py — автокликер для Windows
# pip install pynput keyboard
# Запуск: python autoclicker_pc.py

import time
import random
import threading
import keyboard
from pynput.mouse import Controller, Button

# ============================================================
# НАСТРОЙКИ (можно менять)
# ============================================================

MIN_DELAY = 0.08          # минимальная задержка между кликами (сек)
MAX_DELAY = 0.15          # максимальная задержка (сек)
CLICK_BUTTON = Button.left  # кнопка: left / right / middle
DOUBLE_CLICK = False      # True — двойной клик

HOTKEY_START = "f6"       # старт/стоп
HOTKEY_CAPTURE = "f7"     # добавить позицию курсора
HOTKEY_CLEAR = "f9"       # очистить позиции
HOTKEY_EXIT = "f8"        # выход

# ============================================================
# ЛОГИКА
# ============================================================

mouse = Controller()
running = False
positions = []
current_index = 0
lock = threading.Lock()


def click_loop():
    global current_index
    while True:
        if running:
            with lock:
                if positions:
                    pos = positions[current_index % len(positions)]
                    current_index += 1
                else:
                    pos = None
            if pos is not None:
                mouse.position = pos
            mouse.click(CLICK_BUTTON)
            if DOUBLE_CLICK:
                time.sleep(0.02)
                mouse.click(CLICK_BUTTON)
            time.sleep(random.uniform(MIN_DELAY, MAX_DELAY))
        else:
            time.sleep(0.05)


def toggle_running():
    global running
    running = not running
    print("▶ ЗАПУЩЕН" if running else "⏸ ОСТАНОВЛЕН")


def capture_position():
    x, y = mouse.position
    with lock:
        positions.append((x, y))
    print(f"📍 Позиция #{len(positions)}: ({x}, {y})")


def clear_positions():
    with lock:
        positions.clear()
    print("🗑 Список очищен")


def exit_app():
    print("Выход...")
    keyboard.unhook_all()
    raise SystemExit


def main():
    print("=" * 50)
    print("АВТОКЛИКЕР ДЛЯ WINDOWS")
    print("F6 — старт/стоп")
    print("F7 — добавить позицию курсора")
    print("F9 — очистить позиции")
    print("F8 — выход")
    print("=" * 50)

    t = threading.Thread(target=click_loop, daemon=True)
    t.start()

    keyboard.add_hotkey(HOTKEY_START, toggle_running)
    keyboard.add_hotkey(HOTKEY_CAPTURE, capture_position)
    keyboard.add_hotkey(HOTKEY_CLEAR, clear_positions)
    keyboard.add_hotkey(HOTKEY_EXIT, exit_app)

    keyboard.wait()


if __name__ == "__main__":
    main()
